#!/usr/bin/env python3

import time
import rospy
import torch
import cv2
import numpy as np
import mediapipe as mp
from sensor_msgs.msg import CameraInfo, Image, LaserScan
from cv_bridge import CvBridge, CvBridgeError
from cohan_msgs.msg import TrackedAgents, TrackedAgent, TrackedSegment, TrackedSegmentType, AgentType
from geometry_msgs.msg import AccelWithCovariance, PoseWithCovariance, TwistWithCovariance
#import pyrealsense2 as rs
import tf2_ros
import tf2_geometry_msgs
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
        self.people_pub = rospy.Publisher('/tracked_agents', TrackedAgents, queue_size=10)

        # Modello mediapipe
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose()

        self.depth_image = None
        self.color_image = None
        self.camera_info = None

        self.prev_position = None
        self.prev_velocity = None
        self.prev_time = None

        # Buffer e listener per la trasformazione tf
        self.tf_buffer = tf2_ros.Buffer(rospy.Duration(2.0))
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer)

        self.new_color_image = False
        self.new_depth_image = False

    def image_callback(self, data, depth_msg):
        try:
            self.color_image = self.bridge.imgmsg_to_cv2(data, "bgr8")
            self.depth_image = self.bridge.imgmsg_to_cv2(depth_msg, "16UC1")
            self.new_color_image = True
            self.new_depth_image = True
        except CvBridgeError as e:
            rospy.logerr(e)

    def depth_callback(self, msg):
        try:
            self.depth_image = self.bridge.imgmsg_to_cv2(msg, "16UC1")
            self.new_depth_image = True
        except CvBridgeError as e:
            rospy.logerr(e)

    def camera_info_callback(self, data):
        self.camera_info = data


    def detect_person(self, cv_image):
        image_rgb = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        results = self.pose.process(image_rgb)
        if results.pose_landmarks:
            # Utilizza il punto centrale dei fianchi (landmarks 23 e 24) per rappresentare la posizione della persona
            hip_landmark = results.pose_landmarks.landmark[self.mp_pose.PoseLandmark.LEFT_HIP]
            center_x = int(hip_landmark.x * cv_image.shape[1])
            center_y = int(hip_landmark.y * cv_image.shape[0])
            depth = self.depth_image[center_y, center_x] / 100.0  # Convert depth to meters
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
    
    def transform_and_publish_coordinates(self, x, y, z):
        tracked_agents = TrackedAgents()
        t_agent = TrackedAgent()
        t_segment = TrackedSegment()
        point_robot = tf2_geometry_msgs.PointStamped()
        vel_msg = TwistWithCovariance()
        accel_msg = AccelWithCovariance()
        point_robot.header.frame_id = "locobot/camera_link"
        point_robot.header.stamp = rospy.Time.now()
        point_robot.point.x = x
        point_robot.point.y = y
        point_robot.point.z = z
        agent_pose = PoseWithCovariance()

        try:
            transform = self.tf_buffer.lookup_transform("map", point_robot.header.frame_id, rospy.Time(0), rospy.Duration(0.2))
            point_world = tf2_geometry_msgs.do_transform_point(point_robot, transform)
            
            print("Position world:")
            print(f"    x_world: {point_world.point.x}")
            print(f"    y_world: {point_world.point.y}")
            print(f"    z_world: {point_world.point.z}")
            agent_pose.pose.position.x = point_world.point.x
            agent_pose.pose.position.y = point_world.point.y
            agent_pose.pose.position.z = point_world.point.z
            agent_pose.covariance = [0.1] * 36
            
            #self.people_pub.publish(point_world)

            current_position = (point_world.point.x, point_world.point.y, point_world.point.z)
            current_time = time.time()

            if self.prev_position is not None and self.prev_time is not None:
                dt = current_time - self.prev_time
                velocity = (
                    (current_position[0] - self.prev_position[0]) / dt,
                    (current_position[1] - self.prev_position[1]) / dt,
                    (current_position[2] - self.prev_position[2]) / dt,
                )
                print("Velocity world:")
                print(f"    x_world: {velocity[0]}")
                print(f"    y_world: {velocity[1]}")
                print(f"    z_world: {velocity[2]}")

                if self.prev_velocity is not None:
                    acceleration = (
                        (velocity[0] - self.prev_velocity[0]) / dt,
                        (velocity[1] - self.prev_velocity[1]) / dt,
                        (velocity[2] - self.prev_velocity[2]) / dt,
                    )

                    
                    accel_msg.accel.linear.x = acceleration[0]
                    accel_msg.accel.linear.y = acceleration[1]
                    accel_msg.accel.linear.z = acceleration[2]
                    accel_msg.covariance = [0.1] * 36
                    #self.accel_pub.publish(accel_msg)
                    print("Acceleration world:")
                    print(f"    x_world: {acceleration[0]}")
                    print(f"    y_world: {acceleration[1]}")
                    print(f"    z_world: {acceleration[2]}")

                
                vel_msg.twist.linear.x = velocity[0]
                vel_msg.twist.linear.y = velocity[1]
                vel_msg.twist.linear.z = velocity[2]
                vel_msg.covariance = [0.1] * 36
                #self.vel_pub.publish(vel_msg)

                self.prev_velocity = velocity

            self.prev_position = current_position
            self.prev_time = current_time

            
            t_segment.pose = agent_pose
            t_segment.twist = vel_msg
            t_segment.accel = accel_msg
            t_segment.type = TrackedSegmentType.TORSO

            t_agent.track_id = 1
            t_agent.state = TrackedAgent.MOVING
            t_agent.type = AgentType.HUMAN
            t_agent.name = "agent_1"
            t_agent.segments.append(t_segment)
            
            tracked_agents.header.stamp = rospy.Time.now()
            tracked_agents.header.frame_id = "map"
            tracked_agents.agents.append(t_agent)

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