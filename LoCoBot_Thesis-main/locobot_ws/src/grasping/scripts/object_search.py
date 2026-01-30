#!/usr/bin/env python3

import rospy
import cv2
import torch
import sys
from sensor_msgs.msg import Image
from std_msgs.msg import String
from interbotix_xs_msgs.msg import JointSingleCommand
from cv_bridge import CvBridge
from ultralytics import YOLO

class ObjectDetector:
    def __init__(self, target_object_class):
        self.bridge = CvBridge()
        self.model = YOLO('yolov8s-seg.pt')  
        self.tilt_angles = [-0.1, 0.7]
        self.current_tilt_index = 0
        self.target_object_class = target_object_class  # Classe dell'oggetto da cercare
        self.image_sub = rospy.Subscriber('/locobot/camera/color/image_raw', Image, self.image_callback)
        self.joint_pub = rospy.Publisher('/locobot/commands/joint_single', JointSingleCommand, queue_size=10)
        self.grasping_pub = rospy.Publisher('/grasping/start', String, queue_size=10)
        self.detection_timeout = 10  # Tempo massimo in secondi per cercare a una determinata inclinazione
        self.detection_start_time = rospy.Time.now()

    def image_callback(self, msg):
        cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        results = self.model(cv_image)
        annotated_frame = results[0].plot()

        if results[0].masks is None:
            masks = []
        else:
            masks = results[0].masks.data.numpy()
        labels = results[0].boxes.cls.int().cpu().tolist()

        found_target_object = False
        for i, mask in enumerate(masks):
            if labels[i] == self.target_object_class:  
                found_target_object = True
                break

        if found_target_object:
            rospy.loginfo(f"Object with class {self.target_object_class} detected!")
            self.display_image(annotated_frame)
            self.activate_grasping()
            rospy.signal_shutdown(f"Object with class {self.target_object_class} found and grasping node activated.")
        else:
            rospy.loginfo(f"Object with class {self.target_object_class} not detected.")
            if (rospy.Time.now() - self.detection_start_time).to_sec() > self.detection_timeout:
                self.current_tilt_index = (self.current_tilt_index + 1) % len(self.tilt_angles)
                
                if self.current_tilt_index == 0:
                    # rospy.logwarn(f"Object with class {self.target_object_class} not found after scanning all tilt angles.")
                    
                    rospy.signal_shutdown("fail")
                
                self.set_camera_tilt(self.tilt_angles[self.current_tilt_index])
                self.detection_start_time = rospy.Time.now()

    def set_camera_tilt(self, angle):
        msg = JointSingleCommand()
        msg.name = 'tilt'
        msg.cmd = angle
        self.joint_pub.publish(msg)
        rospy.loginfo(f"Camera tilt set to {angle}")

    def activate_grasping(self):
        rospy.loginfo("Activating grasping node.")
        tilt_angle = self.tilt_angles[self.current_tilt_index]
        msg = String(data=f"start:{tilt_angle}")
        self.grasping_pub.publish(msg)

    def display_image(self, image):
        cv2.imshow('YOLO Detection', image)
        cv2.waitKey(1)

if __name__ == '__main__':
    rospy.init_node('object_detector', anonymous=True)
    try:
        if len(sys.argv) < 2:
            rospy.logerr("Please specify the object class number as argument.")
            sys.exit(1)

        target_object_class = int(sys.argv[1])
        detector = ObjectDetector(target_object_class)
        rospy.spin()
    except KeyboardInterrupt:
        rospy.loginfo("Shutting down")
    cv2.destroyAllWindows()
