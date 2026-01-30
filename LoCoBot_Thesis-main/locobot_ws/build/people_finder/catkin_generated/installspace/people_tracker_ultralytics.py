#!/usr/bin/env python3

import time
import rospy
import torch
import numpy as np
from ultralytics import YOLO
from sensor_msgs.msg import CameraInfo, Image, LaserScan
from cv_bridge import CvBridge, CvBridgeError
from people_msgs.msg import People, Person
from geometry_msgs.msg import Point
#import pyrealsense2 as rs
import tf2_ros
import tf2_geometry_msgs
from tf2_ros import LookupException, ConnectivityException, ExtrapolationException
import threading

class PeopleDetector:
    def __init__(self):
        rospy.init_node('people_detector', anonymous=True)

        self.bridge = CvBridge()

        # Subscriber per immagini dalla RealSense
        self.color_sub = rospy.Subscriber('/locobot/camera/color/image_raw', Image, self.color_callback)
        self.depth_sub = rospy.Subscriber('/locobot/camera/aligned_depth_to_color/image_raw', Image, self.depth_callback)
        self.camera_info_sub = rospy.Subscriber('/locobot/camera/color/camera_info', CameraInfo, self.camera_info_callback)
        # Subscriber per dati dal LiDAR
        #self.lidar_sub = rospy.Subscriber('/locobot/scan', LaserScan)

        # Publisher per le coordinate delle persone
        self.people_pub = rospy.Publisher('/people', People, queue_size=10)

        # Modello YOLOv5
        self.model = YOLO("yolov8n.pt")

        self.depth_image = None
        self.color_image = None
        self.camera_info = None

        self.prev_positions = {}
        self.prev_velocities = {}
        self.prev_times = {}
        
        # Buffer e listener per la trasformazione tf
        self.tf_buffer = tf2_ros.Buffer(rospy.Duration(2.0))
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer)

        self.detection_thread = threading.Thread(target=self.detection_loop)
        self.detection_thread.daemon = True
        self.detection_thread.start()
        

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


    def detect_person(self, cv_image):
        results = self.model.track(cv_image, conf=0.3, iou=0.5, show=True) # show=True,
        # Get the boxes and track IDs
        boxes = results[0].boxes.xyxy.cpu()
        labels = results[0].boxes.cls.int().cpu().tolist()
        if results[0].boxes.id is not None:
            track_ids = results[0].boxes.id.int().cpu().tolist()
        else:
            track_ids = []

        detected_persons = []
        for label, box, track_id in zip(labels, boxes, track_ids):
            if label == 0:  # person detected
                x, y, w, h = box

                x1, y1, x2, y2 = map(int, (x, y, w, h))

                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2

                depth = self.depth_image[center_y, center_x] / 1000
                print(f"    DEPTH:{depth},     id:{track_id}")
                detected_persons.append((center_x, center_y, depth, track_id))

                
        return detected_persons
    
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
                trans = self.tf_buffer.lookup_transform(target_frame, source_frame, time, rospy.Duration(1.0))
                return trans
            except (LookupException, ConnectivityException, ExtrapolationException):
                rospy.sleep(0.1)
        raise LookupException("Transform not available")
    
    def transform_and_publish_coordinates(self, detected_persons):

        tracked_agents = People()
        tracked_agents.header.stamp = rospy.Time.now()
        tracked_agents.header.frame_id = "map"

        for (center_x, center_y, depth, track_id) in detected_persons:
            X, Y, Z = self.pixel_to_camera_coords(center_x, center_y, depth)
            point_robot = tf2_geometry_msgs.PointStamped()
            point_robot.header.frame_id = "locobot/camera_depth_link"
            point_robot.header.stamp = rospy.Time.now()
            point_robot.point.x = X
            point_robot.point.y = Y
            point_robot.point.z = Z

            try:
                transform = self.wait_for_transform("map", point_robot.header.frame_id, point_robot.header.stamp, rospy.Duration(4.0))
                #transform = self.tf_buffer.lookup_transform("map", point_robot.header.frame_id, rospy.Time(0), rospy.Duration(0.2))
                point_world = tf2_geometry_msgs.do_transform_point(point_robot, transform)
                
                # print("Position world:")
                # print(f"    x_world: {point_world.point.x}")
                # print(f"    y_world: {point_world.point.y}")
                # print(f"    z_world: {point_world.point.z}")
                

                current_position = (point_world.point.x, point_world.point.y, point_world.point.z)
                current_time = time.time()

                if track_id in self.prev_positions and track_id in self.prev_times:
                    dt = current_time - self.prev_times[track_id]
                    velocity = Point()
                    velocity.x = (current_position[0] - self.prev_positions[track_id][0]) / dt
                    velocity.y = (current_position[1] - self.prev_positions[track_id][1]) / dt
                    velocity.z = (current_position[2] - self.prev_positions[track_id][2]) / dt
                    self.prev_velocities[track_id] = velocity
                else:
                    velocity = Point()
                    velocity.x = 0
                    velocity.y = 0
                    velocity.z = 0

                    
                    # print("Velocity world:")
                    # print(f"    x_world: {velocity.x}")
                    # print(f"    y_world: {velocity.y}")
                    # print(f"    z_world: {velocity.z}")

                    

                self.prev_positions[track_id] = current_position
                self.prev_times[track_id] = current_time

                agent = Person()
                agent.name = f"agent_{track_id}"
                agent.position.x = point_world.point.x
                agent.position.y = point_world.point.y
                agent.position.z = point_world.point.z
                agent.velocity = velocity
                agent.reliability = 1.0

                tracked_agents.people.append(agent)
                
            except tf2_ros.LookupException as ex: 
                rospy.logwarn(ex)
            except tf2_ros.ExtrapolationException as ex:
                rospy.logwarn(ex)
        self.people_pub.publish(tracked_agents)

    def detection_loop(self):
        rate = rospy.Rate(50)  # Set the rate to 30 Hz
        while not rospy.is_shutdown():
            if self.color_image is not None and self.depth_image is not None:
                detected_persons = self.detect_person(self.color_image)
                if detected_persons:
                    self.transform_and_publish_coordinates(detected_persons)
                else:
                    rospy.loginfo("No person detected")
            rate.sleep()
    
    def run(self):
        rospy.spin()

    # def run(self):
    #     rate = rospy.Rate(200)
    #     while not rospy.is_shutdown():
    #         if self.color_image is not None and self.depth_image is not None:
    #             detected_persons = self.detect_person(self.color_image)
    #             if detected_persons:
    #                 self.transform_and_publish_coordinates(detected_persons)
    #             else:
    #                 rospy.loginfo("No person detected")
    #         rate.sleep()
if __name__ == '__main__':
    try:
        detector = PeopleDetector()
        detector.run()
    except rospy.ROSInterruptException:
        pass
