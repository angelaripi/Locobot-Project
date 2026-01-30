#!/usr/bin/env python3

import rospy
import subprocess
from grasping.srv import FindAndGraspObject, FindAndGraspObjectResponse
from interbotix_xs_msgs.msg import JointSingleCommand
from std_msgs.msg import String, Bool

class FindAndGraspService:
    def __init__(self):
        rospy.init_node('find_and_grasp_service')

        # Flag per tracciare se un messaggio è stato pubblicato su /grasping/start
        self.message_received = False
        self.result = True

        # Creazione del service
        self.service = rospy.Service('find_and_grasp_object', FindAndGraspObject, self.handle_find_and_grasp)

        # Subscriber al topic /grasping/start
        self.grasping_start_sub = rospy.Subscriber('/grasping/start', String, self.grasping_start_callback)

        self.joint_pub = rospy.Publisher('/locobot/commands/joint_single', JointSingleCommand, queue_size=10)

        self.result_pose = rospy.Subscriber('/grasping/result', Bool, self.result_callback)

    def grasping_start_callback(self, msg):
        """Callback che viene chiamata quando un messaggio viene ricevuto su /grasping/start."""
        rospy.loginfo("Message received on /grasping/start")
        self.message_received = True

    def result_callback(self, msg):
        rospy.loginfo(msg)
        if not msg.data:
            self.result = False

    def handle_find_and_grasp(self, req):
        target_object_class = req.target_object_class
        rospy.loginfo(f"Received request to find and grasp object with class: {target_object_class}")
        self.set_camera_tilt(-0.1)
        
        try:
            # Step 1: Lancia il nodo di grasping_pose con rosrun
            rospy.loginfo("Launching grasping_pose node...")
            grasping_pose_process = subprocess.Popen(["rosrun", "grasping", "grasping_pose.py", str(target_object_class)])

            # Step 2: Lancia il nodo di ricerca dell'oggetto con rosrun
            rospy.loginfo("Launching object_search node...")
            object_search_process = subprocess.Popen(["rosrun", "grasping", "object_search.py", str(target_object_class)])

            # Attendi il completamento dei processi
            object_search_process.wait()
            
            if not self.message_received:
                rospy.logwarn(f"Object search failed (class {target_object_class} not found).")
                grasping_pose_process.terminate()
                return FindAndGraspObjectResponse(success=False)

            grasping_pose_process.wait()

            if not self.result:
                rospy.logwarn(f"Object search failed (class {target_object_class} not found).")
                return FindAndGraspObjectResponse(success=False)

            rospy.loginfo("Grasping completed successfully.")
            self.set_camera_tilt(-0.1)
            return FindAndGraspObjectResponse(success=True)

        except Exception as e:
            rospy.logerr(f"Error launching nodes: {str(e)}")
            return FindAndGraspObjectResponse(success=False)

    def set_camera_tilt(self, angle):
        msg = JointSingleCommand()
        msg.name = 'tilt'
        msg.cmd = angle
        self.joint_pub.publish(msg)
        rospy.loginfo(f"Camera tilt set to {angle}")


if __name__ == '__main__':
    try:
        service = FindAndGraspService()
        rospy.spin()
    except rospy.ROSInterruptException:
        rospy.loginfo("Service node terminated.")
