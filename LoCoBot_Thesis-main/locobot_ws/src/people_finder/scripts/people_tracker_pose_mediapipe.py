#!/usr/bin/env python3

import time
import rospy
import numpy as np
import mediapipe as mp
from sensor_msgs.msg import CameraInfo, Image
from cv_bridge import CvBridge, CvBridgeError
from people_msgs.msg import People, Person
from geometry_msgs.msg import Point
import cv2
import tf2_ros
import tf2_geometry_msgs
from tf2_ros import LookupException, ConnectivityException, ExtrapolationException
from message_filters import ApproximateTimeSynchronizer, Subscriber

class PeopleDetector:
    def __init__(self):
        rospy.init_node('people_detector', anonymous=True)

        self.bridge = CvBridge()

        # Subscriber per immagini dalla RealSense
        self.color_sub = Subscriber('/locobot/camera/color/image_raw', Image)
        self.depth_sub = Subscriber('/locobot/camera/aligned_depth_to_color/image_raw', Image)
        self.camera_info_sub = rospy.Subscriber('/locobot/camera/color/camera_info', CameraInfo, self.camera_info_callback)
        # Subscriber per dati dal LiDAR
        #self.lidar_sub = rospy.Subscriber('/locobot/scan', LaserScan, self.lidar_callback)
        ats = ApproximateTimeSynchronizer([self.color_sub, self.depth_sub], queue_size=10, slop=0.5)
        ats.registerCallback(self.image_callback)
        # Publisher per le coordinate delle persone
        self.people_pub = rospy.Publisher('/people', People, queue_size=10)

        # MediaPipe Pose model
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose()

        self.depth_image = None
        self.color_image = None
        self.camera_info = None

        self.prev_position = None
        self.prev_velocity = None
        self.prev_time = None

        # Buffer e listener per la trasformazione tf
        self.tf_buffer = tf2_ros.Buffer(rospy.Duration(10.0))
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer)

        # Wait for simulation time to be published
        self.wait_for_sim_time()

    def wait_for_sim_time(self):
        while not rospy.Time.now():
            rospy.loginfo("Waiting for simulation time to be available...")
            rospy.sleep(1.0)



    def image_callback(self, data, depth_msg):
        try:
            self.color_image = self.bridge.imgmsg_to_cv2(data, "bgr8")
            self.depth_image = self.bridge.imgmsg_to_cv2(depth_msg, "16UC1")
            self.new_color_image = True
            self.new_depth_image = True
        except CvBridgeError as e:
            rospy.logerr(e)
        

    # def color_callback(self, data):
    #     try:
    #         self.color_image = self.bridge.imgmsg_to_cv2(data, "bgr8")
    #     except CvBridgeError as e:
    #         rospy.logerr(e)

    # def depth_callback(self, msg):
    #     try:
    #         self.depth_image = self.bridge.imgmsg_to_cv2(msg, "16UC1")
    #     except CvBridgeError as e:
    #         rospy.logerr(e)

    def camera_info_callback(self, data):
        self.camera_info = data

    def detect_person(self, cv_image):
        input_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        results = self.pose.process(input_image)

        if results.pose_landmarks:
            left_ankle = results.pose_landmarks.landmark[self.mp_pose.PoseLandmark.LEFT_ANKLE]
            right_ankle = results.pose_landmarks.landmark[self.mp_pose.PoseLandmark.RIGHT_ANKLE]

            if left_ankle.visibility >= 0.5 and right_ankle.visibility >= 0.5:
                center_x = int((left_ankle.x * cv_image.shape[1] + right_ankle.x * cv_image.shape[1]) / 2)
                center_y = int((left_ankle.y * cv_image.shape[0] + right_ankle.y * cv_image.shape[0]) / 2)
                depth = self.depth_image[center_y, center_x] / 1000.0  # Convert depth to meters

                return center_x, center_y, depth
        return None, None, None
    
    def pixel_to_camera_coords(self, x, y, depth):
        if self.camera_info is None:
            rospy.logwarn("Camera info not received yet")
            return None

        fx = self.camera_info.K[0]
        fy = self.camera_info.K[4]
        cx = self.camera_info.K[2]
        cy = self.camera_info.K[5]

        X = (x - cx) * depth / fx
        Y = (y - cy) * depth / fy
        Z = depth

        return X, Y, Z
    
    def wait_for_transform(self, target_frame, source_frame, time, timeout):
        start_time = rospy.Time.now()
        while (rospy.Time.now() - start_time) < timeout:
            try:
                common_time = self.tf_buffer.get_latest_common_time(target_frame, source_frame)
                trans = self.tf_buffer.lookup_transform(target_frame, source_frame, common_time, rospy.Duration(10.0))
                return trans
            except (LookupException, ConnectivityException, ExtrapolationException):
                rospy.sleep(0.1)
        raise LookupException("Transform not available")
    
    def transform_and_publish_coordinates(self, x, y, z):

        tracked_agents = People()
        agent = Person()
        point_robot = tf2_geometry_msgs.PointStamped()
        velocity = Point()
        point_robot.header.frame_id = "locobot/camera_link"
        point_robot.header.stamp = rospy.Time.now()
        point_robot.point.x = x
        point_robot.point.y = y
        point_robot.point.z = z

        try:
            # transform = self.wait_for_transform("map", point_robot.header.frame_id, point_robot.header.stamp, rospy.Duration(4.0))
            # point_world = tf2_geometry_msgs.do_transform_point(point_robot, transform)
            # Use the latest common time for transformation
            # latest_time = self.tf_buffer.get_latest_common_time("map", point_robot.header.frame_id)
            # transform = self.tf_buffer.lookup_transform("map", point_robot.header.frame_id, latest_time, rospy.Duration(1.0))
            # point_world = tf2_geometry_msgs.do_transform_point(point_robot, transform)
            transform = self.tf_buffer.lookup_transform("map", point_robot.header.frame_id, rospy.Time(0), rospy.Duration(1.0))
            point_world = tf2_geometry_msgs.do_transform_point(point_robot, transform)

            
            print("Position world:")
            print(f"    x_world: {point_world.point.x}")
            print(f"    y_world: {point_world.point.y}")
            print(f"    z_world: {point_world.point.z}")
            
            current_position = (point_world.point.x, point_world.point.y, point_world.point.z)
            current_time = time.time()

            if self.prev_position is not None and self.prev_time is not None:
                dt = current_time - self.prev_time
                velocity.x = (current_position[0] - self.prev_position[0]) / dt
                velocity.y = (current_position[1] - self.prev_position[1]) / dt
                velocity.z = (current_position[2] - self.prev_position[2]) / dt
                
                print("Velocity world:")
                print(f"    x_world: {velocity.x}")
                print(f"    y_world: {velocity.y}")
                print(f"    z_world: {velocity.z}")

                self.prev_velocity = velocity

            self.prev_position = current_position
            self.prev_time = current_time

            tracked_agents.header.stamp = rospy.Time.now()
            tracked_agents.header.frame_id = "map"
            agent.name = "agent_1"
            agent.position.x = point_world.point.x
            agent.position.y = point_world.point.y
            agent.position.z = point_world.point.z
            agent.velocity =  velocity
            agent.reliability = 1.0
            tracked_agents.people.append(agent)

            self.people_pub.publish(tracked_agents)
        except tf2_ros.LookupException as ex: 
            rospy.logwarn(ex)
        except tf2_ros.ExtrapolationException as ex:
            rospy.logwarn(ex)

    def run(self):
        rate = rospy.Rate(10)
        while not rospy.is_shutdown():
            if self.color_image is not None and self.depth_image is not None:
                center_x, center_y, depth = self.detect_person(self.color_image)
                if center_x is not None and center_y is not None and depth is not None:
                    X, Y, Z = self.pixel_to_camera_coords(center_x, center_y, depth)
                    rospy.loginfo(f"3D Coordinates of the person_camera: X={X}, Y={Y}, Z={Z}")
                    self.transform_and_publish_coordinates(X, Y, Z)
                else:
                    rospy.loginfo("No person detected")
            rospy.sleep(1)

if __name__ == '__main__':
    try:
        detector = PeopleDetector()
        detector.run()
    except rospy.ROSInterruptException:
        pass
