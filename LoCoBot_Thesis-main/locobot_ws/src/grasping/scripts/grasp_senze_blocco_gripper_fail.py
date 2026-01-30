#!/usr/bin/env python3

import rospy
import torch
import sys
import numpy as np
from ultralytics import YOLO
from sensor_msgs.msg import CameraInfo, Image
from cv_bridge import CvBridge, CvBridgeError
import cv2
from visualization_msgs.msg import Marker, MarkerArray
from geometry_msgs.msg import Point, Quaternion, Vector3, PoseStamped
from std_msgs.msg import ColorRGBA
import tf2_ros
import tf2_geometry_msgs
import random
import math
from moveit_commander import RobotCommander, PlanningSceneInterface, MoveGroupCommander,  roscpp_initialize, roscpp_shutdown
from moveit_msgs.msg import Grasp
from control_msgs.msg import FollowJointTrajectoryGoal, FollowJointTrajectoryActionGoal
from actionlib_msgs.msg import GoalID
from trajectory_msgs.msg import JointTrajectoryPoint
from interbotix_xs_msgs.msg import JointSingleCommand

# codice per grasping di un oggetto tenendo conto della sua larghezza per determinare l'ampiezza di chiusura del gripper senza che i motori vadano in blocco
# implementazione: si considera il punto del centro di massa (com) in particolare la larghezza della segmentazione dell'oggetto in quel punto e nei 100 px 
# precedenti e successivi, si determina quindi il punto in cui la larghezza è inferiore e si prendono in considerazione i due punti all'estramità della maschera
# a quel punto si trasformano questi due punti nel sistema di riferimento /locobot/base_footprint e se ne calcola la distanza effettiva in modo da calcolare l'ampiezza.
# una volta conosciuto questo valore, tramite delle proporzioni si calcola l'angolo di chiusura del gripper
# a causa di problemi di hardware e precisione questo metodo manda comunque in blocco i motori nel caso di presa altrimenti non stringe abbastanza. sarebbe necessaria 
# una maggiore precisione sia a livello di misurazione dei due punti in maniera da calcolare precisamente la larghezza, sia a livello di calcolo dell'angolo con 
# anche informazioni aggiuntive, sia a livello di hardware in quanto la chiusura del gripper a quel particolare angolo non sempre è precisa.
# potrebbero essere d'aiuto maggiori informazioni come sensori di forza nel gripper per poter avere dei feedback aggiuntivi nel migliorare il metodo.


class GraspingDetector:
    def __init__(self):
        rospy.init_node('grasping_detector', anonymous=True)
        self.bridge = CvBridge()

        # Subscriber per immagini dalla RealSense
        self.color_sub = rospy.Subscriber('/locobot/camera/color/image_raw', Image, self.color_callback)
        self.depth_sub = rospy.Subscriber('/locobot/camera/depth/image_rect_raw', Image, self.depth_callback)
        self.camera_info_sub = rospy.Subscriber('/locobot/camera/color/camera_info', CameraInfo, self.camera_info_callback)

        # Publisher per i marker
        self.marker_pub = rospy.Publisher('/rviz_visual_tools', MarkerArray, queue_size=10)

        # Publisher per il messaggio FollowJointTrajectoryGoal
        self.pickup_pub = rospy.Publisher('/locobot/arm_controller/follow_joint_trajectory/goal', FollowJointTrajectoryActionGoal, queue_size=10)

        # Publisher per il comando singolo del giunto del gripper
        self.gripper_pub = rospy.Publisher('/locobot/commands/joint_single', JointSingleCommand, queue_size=10)

        # Buffer e listener per la trasformazione tf
        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer)

        # Modello YOLOv8
        self.model = YOLO("yolov8n-seg.pt")

        self.depth_image = None
        self.color_image = None
        self.camera_info = None

        # Parametri intrinseci della camera
        self.fx = None
        self.fy = None
        self.cx = None
        self.cy = None

        roscpp_initialize(sys.argv)
        self.robot = RobotCommander('/locobot/robot_description')
        self.scene = PlanningSceneInterface('/locobot')
        self.arm_group_name = "interbotix_arm"  # Nome del gruppo di giunti del braccio
        self.gripper_group_name = "interbotix_gripper"  # Nome del gruppo di giunti del gripper
        self.arm_move_group = MoveGroupCommander(self.arm_group_name, robot_description="/locobot/robot_description", ns="/locobot")
        self.gripper_move_group = MoveGroupCommander(self.gripper_group_name, robot_description="/locobot/robot_description", ns="/locobot")
        self.eef_link = self.arm_move_group.get_end_effector_link()

        # Contatori per i frame e gli angoli di inclinazione
        self.zero = 0
        self.horizontal = 80
        self.frame_count = 0
        self.zero_inclination_count = 0
        self.minus_ninety_inclination_count = 0
        self.gripper_angle = 1.0

        # Inizializza self.mask come None
        self.mask = None

    def color_callback(self, data):
        try:
            self.color_image = self.bridge.imgmsg_to_cv2(data, "bgr8")
        except CvBridgeError as e:
            rospy.logerr(e)

    def depth_callback(self, msg):
        try:
            self.depth_image = self.bridge.imgmsg_to_cv2(msg, "16UC1")
        except CvBridgeError as e:
            rospy.logerr(e)

    def camera_info_callback(self, data):
        self.camera_info = data
        self.fx = data.K[0]
        self.fy = data.K[4]
        self.cx = data.K[2]
        self.cy = data.K[5]

    def create_marker(self, position, orientation, scale, color, marker_id, marker_type):
        marker = Marker()
        marker.header.frame_id = "locobot/base_footprint"
        marker.header.stamp = rospy.Time.now()
        marker.ns = "grasping_detector"
        marker.id = marker_id
        marker.type = marker_type
        marker.action = Marker.ADD
        marker.pose.position = position
        marker.pose.orientation = orientation
        marker.scale = scale
        marker.color = color
        marker.lifetime = rospy.Duration(0)
        return marker

    def pixel_to_camera_coords(self, u, v, depth):
        Z = depth / 1000.0  # Convert depth from mm to meters
        X = (u - self.cx) * Z / self.fx
        Y = (v - self.cy) * Z / self.fy
        return X, Y, Z

    def transform_point(self, u, v, depth):
        X, Y, Z = self.pixel_to_camera_coords(u, v, depth)
        point_camera = tf2_geometry_msgs.PointStamped()
        point_camera.header.frame_id = "locobot/camera_depth_link"
        point_camera.header.stamp = rospy.Time.now()
        point_camera.point.x = X
        point_camera.point.y = Y
        point_camera.point.z = Z
        try:
            transform = self.tf_buffer.lookup_transform("locobot/base_footprint", point_camera.header.frame_id, point_camera.header.stamp, rospy.Duration(1.0))
            point_world = tf2_geometry_msgs.do_transform_point(point_camera, transform)
            return point_world.point
        except (tf2_ros.LookupException, tf2_ros.ConnectivityException, tf2_ros.ExtrapolationException) as e:
            rospy.logerr(e)
            return None

    def publish_markers(self, points, normal=None):
        marker_array = MarkerArray()
        for i, point in enumerate(points):
            if point is not None:
                point_marker = self.create_marker(
                    point,
                    Quaternion(0, 0, 0, 1),
                    Vector3(0.02, 0.02, 0.02),
                    ColorRGBA(0, 1, 0, 1) if i == 0 else ColorRGBA(1, 0, 0, 1),
                    i,
                    Marker.SPHERE
                )
                marker_array.markers.append(point_marker)

        self.marker_pub.publish(marker_array)

    def detect_and_process(self):
        results = self.model(self.color_image)
        annotated_frame = results[0].plot()
        masks = results[0].masks.data.numpy()
        labels = results[0].boxes.cls.int().cpu().tolist()

        for i, mask in enumerate(masks):
            if labels[i] == 76:  # 'scissors'
                self.mask = mask.astype(np.uint8) * 255  # Definisci self.mask qui
                cX, cY = self.calculate_center_of_mass(self.mask)
                if cX is None or cY is None:
                    continue
                depth_center = self.depth_image[cY, cX]
                rospy.loginfo(f"depth {depth_center}")
                cv2.circle(annotated_frame, (cX, cY), 5, (0, 255, 0), -1)
                point1, point2 = self.get_distant_points(self.mask)
                transformed_points = [self.transform_point(cX, cY, depth_center)]
                for point in [point1, point2]:
                    depth = self.depth_image[point[1], point[0]]
                    transformed_point = self.transform_point(point[0], point[1], depth)
                    transformed_points.append(transformed_point)

                for i, p in enumerate(transformed_points):
                    rospy.loginfo(f"Point {i}: x={p.x}, y={p.y}, z={p.z}")

                normal = self.calculate_normal(transformed_points)
                if normal is None:
                    rospy.logerr("Normal vector is zero. The points may be collinear.")
                    continue

                rospy.loginfo(f"Normal vector: a={normal[0]}, b={normal[1]}, c={normal[2]}")
                d = - (normal[0] * transformed_points[0].x + normal[1] * transformed_points[0].y + normal[2] * transformed_points[0].z)
                rospy.loginfo(f"Plane equation: {normal[0]:.2f}x + {normal[1]:.2f}y + {normal[2]:.2f}z + {d:.2f} = 0")

                inclination_angle = self.calculate_inclination_angle(normal)
                rospy.loginfo(f"Inclination angle: {inclination_angle:.2f} degrees")
                
                pitch_angle = self.calculate_pitch_angle(inclination_angle)
                rospy.loginfo(f"Pitch angle: {pitch_angle:.2f} degrees")

                # Incrementa i contatori degli angoli di inclinazione
                if pitch_angle == self.zero:
                    self.zero_inclination_count += 1
                elif pitch_angle == self.horizontal:
                    self.minus_ninety_inclination_count += 1

                left_point, right_point = self.find_extreme_points(self.mask, cX, cY)
                if left_point is None or right_point is None:
                    continue

                depth_left = self.depth_image[left_point[1], left_point[0]]
                depth_right = self.depth_image[right_point[1], right_point[0]]
                if depth_left == 0 :
                    depth_left = depth_center
                    rospy.logerr("Depth at extreme points is zero, skipping this object")
                elif depth_right == 0:
                    depth_right = depth_center

                left_point = self.pixel_to_camera_coords(left_point[0], left_point[1], depth_left)
                right_point = self.pixel_to_camera_coords(right_point[0], right_point[1], depth_right)

                point1_world = self.transform_point(left_point[0], left_point[1], left_point[2])
                point2_world = self.transform_point(right_point[0], right_point[1], right_point[2])
                if point1_world is None or point2_world is None:
                    continue

                width_cm = self.calculate_distance(point1_world, point2_world) * 100  # Convert to cm
                self.gripper_angle = self.calculate_gripper_angle(width_cm)
                rospy.loginfo(f"Width in cm: {width_cm}")
                rospy.loginfo(f"Calculated gripper angle: {self.gripper_angle} degrees")
                # cv2.circle(annotated_frame, (left_point[0], left_point[1]), 5, (0, 255, 0), -1)
                # cv2.circle(annotated_frame, (right_point[0], right_point[1]), 5, (0, 255, 0), -1)
                rospy.loginfo(f"x.left {point1_world.x} y.left {point1_world.y}, z.left {point1_world.z},x.right {point2_world.x} y.right {point2_world.y}, z.right {point2_world.z}")

                self.publish_markers(transformed_points, normal=normal)

        cv2.imshow("YOLOv8 result", annotated_frame)
        cv2.waitKey(1)

        self.frame_count += 1

    def find_extreme_points(self, mask, cX, cY, range_pixels=100):
        heights, widths = mask.shape
        min_width = float('inf')
        left_point = None
        right_point = None
        for y in range(max(0, cY-range_pixels), min(heights, cY+range_pixels+1)):
            row = mask[y, :] 
            points = np.where(row == 255)[0]
            if len(points) > 0:
                current_width = points[-1] - points[0]
                if current_width < min_width:
                    min_width = current_width
                    left_point = (points[0], y)
                    right_point = (points[-1], y)
        return left_point, right_point
    
    def calculate_distance(self, point1, point2):
        return math.sqrt((point1.x - point2.x) ** 2 + (point1.y - point2.y) ** 2 + (point1.z - point2.z) ** 2)

    def calculate_gripper_angle(self, width_cm, max_width_cm=5.5, max_angle=1.0):
        width_cm -= 0.1
        if width_cm > max_width_cm:
            rospy.logwarn("Object too wide for the gripper to handle.")
            return  self.gripper_angle # Indica che l'oggetto è troppo grande da afferrare

        if width_cm > 2.1:
            # Calcola proporzionalmente tra 2.1 cm e 5.5 cm
            angle = ((width_cm - 2.1) / (max_width_cm - 2.1)) * max_angle
        elif abs(width_cm - 2.1) < 0.1:
            # Se la larghezza è circa 2.1 cm
            angle = 0.0
        else:
            # Calcola proporzionalmente per larghezze inferiori a 2.1 cm
            angle = (width_cm - 2.1) * 0.5  # 1 cm = -0.5 angolo
        # if angle > 0.0:
        #     angle -= 0.05
        # elif angle < 0.0:
        #     angle += 0.05

        return angle 

    def calculate_center_of_mass(self, mask):
        M = cv2.moments(mask)
        if M["m00"] != 0:
            cX = int(M["m10"] / M["m00"])
            cY = int(M["m01"] / M["m00"])
            return cX, cY
        return None, None

    def get_distant_points(self, mask):
        points = np.argwhere(mask == 255)
        if len(points) < 2:
            return None, None
        while True:
            random_indices = random.sample(range(len(points)), 2)
            point1 = points[random_indices[0]]
            point2 = points[random_indices[1]]
            distance = np.linalg.norm(point1 - point2)
            if distance > 10:
                break
        return (int(point1[1]), int(point1[0])), (int(point2[1]), int(point2[0]))

    def calculate_normal(self, points):
        p1, p2, p3 = points[0], points[1], points[2]
        v1 = np.array([p2.x - p1.x, p2.y - p1.y, p2.z - p1.z])
        v2 = np.array([p3.x - p1.x, p3.y - p1.y, p3.z - p1.z])
        normal = np.cross(v1, v2)
        normal_length = np.linalg.norm(normal)
        if normal_length == 0:
            return None
        return normal / normal_length

    def calculate_inclination_angle(self, normal):
        # Calcola l'angolo di inclinazione rispetto al piano orizzontale (asse Z)
        horizontal_plane_normal = np.array([0, 0, 1])
        dot_product = np.dot(normal, horizontal_plane_normal)
        angle = np.arccos(dot_product / (np.linalg.norm(normal) * np.linalg.norm(horizontal_plane_normal)))
        inclination_angle = np.degrees(angle)
        return inclination_angle

    def calculate_pitch_angle(self, inclination_angle):
        if inclination_angle <= 90:
            if inclination_angle > 45:
                return self.zero  # Gripper rivolto in avanti lungo 
            else:
                return self.horizontal  # Gripper rivolto in basso lungo l'asse z
        else:
            new_angle = 180 - inclination_angle
            if new_angle > 45:
                return self.zero  # Gripper rivolto in avanti lungo l'asse x
            else:
                return self.horizontal  # Gripper rivolto in basso lungo l'asse z
           
        


    def open_gripper(self):
        # Pubblica il comando per aprire il gripper
        gripper_cmd = JointSingleCommand()
        gripper_cmd.name = 'gripper'
        gripper_cmd.cmd = 1.0  # Imposta il valore per aprire completamente il gripper
        self.gripper_pub.publish(gripper_cmd)
        rospy.loginfo("Gripper open command published.")

    def close_gripper(self):
        # Pubblica il comando per chiudere il gripper
        gripper_cmd = JointSingleCommand()
        gripper_cmd.name = 'gripper'
        gripper_cmd.cmd = self.gripper_angle # Imposta il valore per chiudere completamente il gripper
        self.gripper_pub.publish(gripper_cmd)
        rospy.loginfo("Gripper close command published.")

    def publish_pickup_goal(self, point, pitch_angle):
        grasp = Grasp()
        grasp.grasp_pose.header.frame_id = "locobot/base_footprint"
        grasp.grasp_pose.header.stamp = rospy.Time.now()
        grasp.grasp_pose.pose.position = point
        grasp.grasp_pose.pose.position.y += 0.03
        if pitch_angle == self.horizontal:
            grasp.grasp_pose.pose.position.z -= 0.02
            grasp.grasp_pose.pose.position.y += 0.02
        
        # Imposta l'orientamento in base al pitch angle calcolato
        quaternion = self.pitch_to_quaternion(pitch_angle)
        grasp.grasp_pose.pose.orientation = quaternion

        if pitch_angle == 0:
            grasp.pre_grasp_approach.direction.vector.x = point.x - 0.1
        else:
            grasp.pre_grasp_approach.direction.vector.z = point.z + 0.2
        grasp.pre_grasp_approach.min_distance = 0.095
        grasp.pre_grasp_approach.desired_distance = 0.115

        if pitch_angle == 0:
            grasp.post_grasp_retreat.direction.vector.x = point.x - 0.1
        else:
            grasp.post_grasp_retreat.direction.vector.z = point.z + 0.1
        grasp.post_grasp_retreat.min_distance = 0.1
        grasp.post_grasp_retreat.desired_distance = 0.25

        self.open_gripper()
        
        # Pianifica la sequenza di movimenti
        self.arm_move_group.set_pose_target(grasp.grasp_pose.pose)

        # Pianifica il movimento per avvicinarsi all'oggetto
        plan = self.arm_move_group.plan()

        if plan[0]:
            rospy.loginfo("Planning to grasp successful.")
            self.arm_move_group.execute(plan[1], wait=True)

            # Chiudi il gripper
            rospy.loginfo("Closing the gripper.")
            self.close_gripper()
            rospy.sleep(2.0)

            # Pianifica il movimento per sollevare l'oggetto
            retreat_pose = grasp.grasp_pose.pose
            if pitch_angle == self.zero:
                retreat_pose.position.x -= 0.1
            else:
                retreat_pose.position.z += 0.1
            self.arm_move_group.set_pose_target(retreat_pose)
            plan = self.arm_move_group.plan()

            if plan[0]:
                self.arm_move_group.execute(plan[1], wait=True)
                rospy.loginfo("Grasping and lifting object successful.")
            else:
                rospy.logerr("Failed to plan retreat after grasping.")
        else:
            rospy.logerr("Planning to grasp failed.")

    def pitch_to_quaternion(self, pitch_angle):
        # Converti il pitch angle in radianti
        pitch_rad = np.radians(pitch_angle)
        
        # Calcola il quaternione corrispondente (solo per il pitch)
        q = Quaternion()
        q.w = np.cos(pitch_rad / 2)
        q.x = 0
        q.y = np.sin(pitch_rad / 2)
        q.z = 0
        
        return q

    def run(self):
        rate = rospy.Rate(5)
        while not rospy.is_shutdown():
            if self.color_image is not None and self.depth_image is not None:
                if self.frame_count < 51:
                    self.detect_and_process()
                else:
                    # Calcola l'angolo di pitch finale
                    rospy.loginfo(f"zero: {self.zero_inclination_count}, -50: {self.minus_ninety_inclination_count}")
                    final_pitch_angle = self.zero if self.zero_inclination_count >= self.minus_ninety_inclination_count else self.horizontal
                    rospy.loginfo(f"final pitch angle: {final_pitch_angle}")
                    # Usa l'ultimo centro di massa calcolato
                    if self.mask is not None:
                        cX, cY = self.calculate_center_of_mass(self.mask)
                        if cX is not None and cY is not None:
                            depth_center = self.depth_image[cY, cX]
                            point = self.transform_point(cX, cY, depth_center)
                            
                            # Pubblica il messaggio PickupActionGoal
                            self.publish_pickup_goal(point, final_pitch_angle)
                            
                            rospy.signal_shutdown("PickupActionGoal published and node shutdown.")
                        else:
                            rospy.logerr("Center of mass not found in the mask.")
                    else:
                        rospy.logerr("Mask not available.")
            else:
                rospy.loginfo("Waiting for images...")
            rate.sleep()

if __name__ == '__main__':
    try:
        detector = GraspingDetector()
        detector.run()
    except rospy.ROSInterruptException:
        pass
