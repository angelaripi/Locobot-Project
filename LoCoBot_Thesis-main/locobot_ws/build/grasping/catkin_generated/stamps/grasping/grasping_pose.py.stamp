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
from std_msgs.msg import ColorRGBA, String, Bool
import tf2_ros
import tf2_geometry_msgs
import random
import math
from moveit_commander import RobotCommander, PlanningSceneInterface, MoveGroupCommander, roscpp_initialize, roscpp_shutdown
from moveit_msgs.msg import Grasp
from control_msgs.msg import FollowJointTrajectoryGoal, FollowJointTrajectoryActionGoal
from actionlib_msgs.msg import GoalID
from trajectory_msgs.msg import JointTrajectoryPoint
from interbotix_xs_msgs.msg import JointSingleCommand, JointGroupCommand

class GraspingDetector:
    def __init__(self, target_object_class):
        rospy.init_node('grasping_detector', anonymous=True)
        self.bridge = CvBridge()
        self.target_object_class = target_object_class  # Classe dell'oggetto da cercare

        # Subscriber per immagini dalla RealSense
        self.color_sub = rospy.Subscriber('/locobot/camera/color/image_raw', Image, self.color_callback)
        self.depth_sub = rospy.Subscriber('/locobot/camera/depth/image_rect_raw', Image, self.depth_callback)
        self.camera_info_sub = rospy.Subscriber('/locobot/camera/color/camera_info', CameraInfo, self.camera_info_callback)

        # Subscriber per il messaggio di avvio
        self.start_sub = rospy.Subscriber('/grasping/start', String, self.start_callback)

        # Publisher per i marker
        self.marker_pub = rospy.Publisher('/rviz_visual_tools', MarkerArray, queue_size=10)

        # Publisher per il messaggio FollowJointTrajectoryGoal
        self.pickup_pub = rospy.Publisher('/locobot/arm_controller/follow_joint_trajectory/goal', FollowJointTrajectoryActionGoal, queue_size=10)

        # Publisher per il comando singolo del giunto del gripper
        self.gripper_pub = rospy.Publisher('/locobot/commands/joint_single', JointSingleCommand, queue_size=10)

        # Publisher per la posa di sicurezza
        self.safety_pose = rospy.Publisher('/locobot/commands/joint_group', JointGroupCommand, queue_size=10)

        #publisher per pubblicare se la pianificazione della posa è andata a buon fine
        self.result_pub = rospy.Publisher('/grasping/result', Bool, queue_size=10)

        # Buffer e listener per la trasformazione tf
        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer)

        # Modello YOLOv8
        self.model = YOLO("yolov8s-seg.pt")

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

        # Inizializza self.mask come None
        self.mask = None

        # Flag per indicare se il nodo deve iniziare a funzionare
        self.start_flag = False
        self.camera_tilt_angle = None

    def start_callback(self, msg):
        data = msg.data.split(':')
        if data[0] == "start":
            self.camera_tilt_angle = float(data[1])
            self.start_flag = True
            rospy.loginfo(f"Grasping process started with camera tilt angle: {self.camera_tilt_angle}")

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

        # Verifica se ci sono rilevamenti
        if results[0].masks is None:
            rospy.loginfo("No detections found.")
            return

        annotated_frame = results[0].plot()
        masks = results[0].masks.data.numpy()
        labels = results[0].boxes.cls.int().cpu().tolist()

        for i, mask in enumerate(masks):
            if labels[i] == self.target_object_class: 
                self.mask = mask.astype(np.uint8) * 255
                cX, cY = self.calculate_center_of_mass(self.mask)
                if cX is None or cY is None:
                    continue
                depth_center = self.depth_image[cY, cX]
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

                self.publish_markers(transformed_points, normal=normal)

        cv2.imshow("YOLOv8 result", annotated_frame)
        cv2.waitKey(1)

        self.frame_count += 1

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
                return self.zero  # Gripper rivolto in avanti lungo x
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
        gripper_cmd.cmd = 1.0  #  valore per aprire completamente il gripper
        self.gripper_pub.publish(gripper_cmd)
        rospy.loginfo("Gripper open command published.")

    def close_gripper(self):
        # Pubblica il comando per chiudere il gripper
        gripper_cmd = JointSingleCommand()
        gripper_cmd.name = 'gripper'
        gripper_cmd.cmd = -1.0  # valore per chiudere completamente il gripper
        self.gripper_pub.publish(gripper_cmd)
        rospy.loginfo("Gripper close command published.")

    def publish_pickup_goal(self, point, pitch_angle):
        grasp = Grasp()
        grasp.grasp_pose.header.frame_id = "locobot/base_footprint"
        grasp.grasp_pose.header.stamp = rospy.Time.now()
        grasp.grasp_pose.pose.position = Point(point.x, point.y, point.z)
        # grasp.grasp_pose.pose.position.y += 0.03  # Aggiustamento della posizione y
        if pitch_angle == self.horizontal:
            grasp.grasp_pose.pose.position.y += 0.05
            grasp.grasp_pose.pose.position.z -=0.05
        rospy.loginfo(f"X GRASP: {grasp.grasp_pose.pose.position.x}")
        # orientamento in base al pitch angle calcolato
        quaternion = self.pitch_to_quaternion(pitch_angle)
        grasp.grasp_pose.pose.orientation = quaternion
        
        # Imposta la posa di pre-grasp
        pre_grasp_pose = PoseStamped()
        pre_grasp_pose.header.frame_id = "locobot/base_footprint"
        pre_grasp_pose.header.stamp = rospy.Time.now()
        pre_grasp_pose.pose.position = Point(point.x, point.y, point.z)
        if pitch_angle == self.zero:
            pre_grasp_pose.pose.position.x -= 0.1  # Avanza di 10 cm nelle x per il pre-grasp
            rospy.loginfo(f"PRE GRASP x: {pre_grasp_pose.pose.position.x}")
        else:
            pre_grasp_pose.pose.position.z += 0.1  # Avanza di 10 cm nelle z per il pre-grasp
        pre_grasp_pose.pose.orientation = quaternion
        
        rospy.loginfo(f"Pre-grasp pose: {pre_grasp_pose.pose.position.x}, {pre_grasp_pose.pose.position.y}, {pre_grasp_pose.pose.position.z}")
        rospy.loginfo(f"Grasp pose: {grasp.grasp_pose.pose.position.x}, {grasp.grasp_pose.pose.position.y}, {grasp.grasp_pose.pose.position.z}")

        self.open_gripper()
        can_proceed_pre_grasp = self.plan_and_move(pre_grasp_pose.pose)
        if can_proceed_pre_grasp:
            can_proceed_grasp = self.plan_and_move(grasp.grasp_pose.pose)
            if can_proceed_grasp:
                self.close_gripper()
                rospy.sleep(2.0)
                retreat_pose = PoseStamped()
                retreat_pose.header.frame_id = "locobot/base_footprint"
                retreat_pose.header.stamp = rospy.Time.now()
                retreat_pose.pose = grasp.grasp_pose.pose
                if pitch_angle == self.zero:
                    retreat_pose.pose.position.x -= 0.1  # Ritira di 10 cm nelle x
                else:
                    retreat_pose.pose.position.z += 0.1  # Ritira di 10 cm nelle z
                done = self.plan_and_move(retreat_pose.pose)
                if done:
                    rospy.loginfo("Grasping and lifting object successful.")
                    self.result_pub.publish(True)
                else:
                    rospy.logerr("Failed to plan retreat after grasping.")
                    self.result_pub.publish(False)
                    rospy.signal_shutdown("fail pose")
            else:
                rospy.logerr("Failed to move to grasp pose.")
                self.result_pub.publish(False)
                rospy.signal_shutdown("fail pose")
        else:
            rospy.logerr("Failed to move to pre-grasp pose.")
            self.result_pub.publish(False)
            rospy.signal_shutdown("fail pose")

    def plan_and_move(self, pose):
        # Pianifica la sequenza di movimenti
        self.arm_move_group.set_pose_target(pose)
        plan = self.arm_move_group.go(wait=True)
        self.arm_move_group.stop()
        self.arm_move_group.clear_pose_targets()
        
        if plan:
            rospy.loginfo("Planning and execution successful.")
            return True
        else:
            rospy.logerr("Planning and execution failed.")
            return False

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
    
    def pub_safety_pose(self, pitch_angle):
        if pitch_angle == self.zero:
            inter_command = JointGroupCommand()
            inter_command.name = 'arm'
            inter_command.cmd = [0.1, -0.6, 0.6, 1.6, 1.9, -1.7]
            self.safety_pose.publish(inter_command)
            rospy.sleep(2.0)
        rospy.loginfo("Executing safety pose")
        command = JointGroupCommand()
        command.name = 'arm'
        command.cmd = [
            0.0, 
            -1.1, 
            1.6, 
            1.6, 
            1.9, 
            -1.7
        ]
        self.safety_pose.publish(command)

    def run(self):
        rate = rospy.Rate(5)
        while not rospy.is_shutdown():
            if self.start_flag:  # Controlla se il nodo è attivo
                if self.color_image is not None and self.depth_image is not None:
                    if self.frame_count < 11:
                        rospy.sleep(0.5)
                        self.detect_and_process()
                    else:
                        # Calcola l'angolo di pitch finale
                        final_pitch_angle = self.zero if self.zero_inclination_count >= self.minus_ninety_inclination_count else self.horizontal

                        # Verifica l'inclinazione della camera e modifica l'angolo di pitch se necessario
                        if final_pitch_angle == self.zero and self.camera_tilt_angle != -0.1:
                            final_pitch_angle = self.horizontal
                        elif final_pitch_angle == self.horizontal and self.camera_tilt_angle != 0.7:
                            final_pitch_angle = self.zero

                        rospy.loginfo(f"Final pitch angle: {final_pitch_angle}")

                        # Usa l'ultimo centro di massa calcolato
                        if self.mask is not None:
                            cX, cY = self.calculate_center_of_mass(self.mask)
                            if cX is not None and cY is not None:
                                depth_center = self.depth_image[cY, cX]
                                point = self.transform_point(cX, cY, depth_center)
                                
                                # Pubblica il messaggio PickupActionGoal
                                self.publish_pickup_goal(point, final_pitch_angle)
                                rospy.sleep(1.0)
                                self.pub_safety_pose(final_pitch_angle)
                                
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
        if len(sys.argv) < 2:
            rospy.logerr("Please specify the object class number as argument.")
            sys.exit(1)

        target_object_class = int(sys.argv[1])
        detector = GraspingDetector(target_object_class)
        detector.run()
    except rospy.ROSInterruptException:
        pass
