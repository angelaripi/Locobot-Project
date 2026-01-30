#!/usr/bin/env python3

import time
import rospy
import torch
import numpy as np
from sensor_msgs.msg import CameraInfo, Image, LaserScan
from cv_bridge import CvBridge, CvBridgeError
from people_msgs.msg import People, Person
from geometry_msgs.msg import Point
#import pyrealsense2 as rs
import tf2_ros
import tf2_geometry_msgs
from tf2_ros import LookupException, ConnectivityException, ExtrapolationException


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
        self.model = torch.hub.load('ultralytics/yolov5', 'yolov5s')  # Load YOLOv5 small model
        self.model.eval()

        self.depth_image = None
        self.color_image = None
        self.camera_info = None

        self.prev_position = None
        self.prev_velocity = None
        self.prev_time = None

        # Buffer e listener per la trasformazione tf
        self.tf_buffer = tf2_ros.Buffer(rospy.Duration(2.0))
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer)
        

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
        results = self.model(cv_image)
        # Itera attraverso ciascun rilevamento di oggetti restituito dal modello YOLOv5.
        for detection in results.xyxy[0]:
            # Estrae le coordinate della bounding box (x1, y1, x2, y2), il punteggio di confidenza (conf) e la classe dell'oggetto (cls) da ciascun rilevamento.
            x1, y1, x2, y2, conf, cls = detection
            if int(cls) == 0:  # Class 0 is 'person'
                # Restituisce le coordinate della bounding box (x1, y1) e le sue dimensioni (larghezza, altezza).
                x1, y1, x2, y2 = map(int, (x1, y1, x2, y2))

                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2
                
                depth = self.depth_image[center_y, center_x]
                print(f"    DEPTH:{     depth},     X:{center_x}")
            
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
                trans = self.tf_buffer.lookup_transform(target_frame, source_frame, time, rospy.Duration(1.0))
                return trans
            except (LookupException, ConnectivityException, ExtrapolationException):
                rospy.sleep(0.1)
        raise LookupException("Transform not available")
    
    def transform_and_publish_coordinates(self, x, y, z):

        tracked_agents = People()
        agent = Person()
        point_robot = tf2_geometry_msgs.PointStamped()
        velocity = Point()
        point_robot.header.frame_id = "locobot/camera_depth_link"
        point_robot.header.stamp = rospy.Time.now()
        point_robot.point.x = x
        point_robot.point.y = y
        point_robot.point.z = z

        try:
            transform = self.wait_for_transform("map", point_robot.header.frame_id, point_robot.header.stamp, rospy.Duration(4.0))
            #transform = self.tf_buffer.lookup_transform("map", point_robot.header.frame_id, rospy.Time(0), rospy.Duration(0.2))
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
