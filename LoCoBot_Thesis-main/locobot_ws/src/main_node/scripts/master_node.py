#!/usr/bin/env python3

import rospy
from std_msgs.msg import String
from app_communication.srv import GetUserMessage
from people_finder.srv import NavigateTo
from grasping.srv import FindAndGraspObject
from std_srvs.srv import Trigger

class MasterNode:
    def __init__(self):
        rospy.init_node('master_node')

        # Inizializzare lo stato e i service proxy
        self.state = 'WAITING'
        self.object_id = None
        self.last_user_message = None
        # rospy.logerr("start")
        rospy.wait_for_service('/get_user_request')
        self.get_user_message = rospy.ServiceProxy('/get_user_request', GetUserMessage)
        # rospy.logerr("user req")
        rospy.wait_for_service('/navigate_to_point')
        self.navigation = rospy.ServiceProxy('/navigate_to_point', NavigateTo)
        # rospy.logerr("nav")
        rospy.wait_for_service('/find_and_grasp_object')
        self.grasp_object = rospy.ServiceProxy('/find_and_grasp_object', FindAndGraspObject)
        # rospy.logerr("grasp")

        rospy.wait_for_service('/launch_gripper_control')
        self.perform_handover = rospy.ServiceProxy('/launch_gripper_control', Trigger)

        rospy.loginfo("MasterNode initialized and waiting for commands.")
        self.run()

    def run(self):
        while not rospy.is_shutdown():
            rospy.logerr(self.state)
            if self.state == 'WAITING':
                self.handle_waiting_state()
            elif self.state == 'NAVIGATE_TO_USER':
                self.navigate_to_user()
            elif self.state == 'FETCH_OBJECT':
                self.fetch_object()
            elif self.state == 'DELIVER_OBJECT':
                self.deliver_object()
            elif self.state == 'RETURN_TO_CHARGING':
                self.return_to_charging()
            rospy.sleep(1)

    def handle_waiting_state(self):
        try:
            rospy.logerr("Waiting for user command...")
            user_message = self.get_user_message()
            # rospy.logerr("messaggio arrivato")
            # Verifica se il messaggio è diverso dall'ultimo ricevuto
            if user_message.user_request != self.last_user_message:
                self.last_user_message = user_message.user_request
                rospy.loginfo(user_message.user_request)

                if user_message.user_request == "hi robot":
                    rospy.loginfo("Received 'hi robot'. Navigating to user.")
                    self.state = 'NAVIGATE_TO_USER'
                elif user_message.user_request == "fine":
                    rospy.loginfo("Received 'fine'. Returning to charging station.")
                    self.state = 'RETURN_TO_CHARGING'
                elif user_message.user_request == "":
                    self.state = 'WAITING'
                else:
                    self.object_id = int(user_message.user_request)
                    rospy.loginfo(f"Received object ID {self.object_id}. Fetching object.")
                    self.state = 'FETCH_OBJECT'
        except rospy.ServiceException as e:
            rospy.logerr(f"Service call failed: {e}")


    def navigate_to_user(self):
        try:
            response = self.navigation("user")
            rospy.sleep(2)
            if response.success:
                rospy.loginfo("Successfully navigated to user.")
                self.state = 'WAITING'
            else:
                rospy.logwarn("Failed to navigate to user. Retrying...")
        except rospy.ServiceException as e:
            rospy.logerr(f"Service call failed: {e}")

    def fetch_object(self):
        try:
            response = self.navigation("cabinet")
            rospy.sleep(2)
            if response.success:
                rospy.loginfo("Arrived at storage. Attempting to grasp object.")
                # self.state = 'DELIVER_OBJECT' #da togliere quando implemento il service del grasping
                grasp_response = self.grasp_object(self.object_id)
                if grasp_response.success:
                    rospy.loginfo("Successfully grasped object.")
                    self.state = 'DELIVER_OBJECT'
                else:
                    rospy.logwarn("Failed to grasp object. Retrying...")
                    self.state = 'WAITING'
            else:
                rospy.logwarn("Failed to navigate to storage. Retrying...")
                self.state = 'WAITING'
        except rospy.ServiceException as e:
            rospy.logerr(f"Service call failed: {e}")

    def deliver_object(self):
        try:
            response = self.navigation("user")
            rospy.sleep(2)
            if response.success:
                rospy.loginfo("Navigated back to user. Performing handover.")
                # self.state = 'WAITING' #da togliere quando implemento il service del handover
                handover_response = self.perform_handover()
                
                if handover_response.success:
                    rospy.loginfo("Successfully handed over object.")
                    
                    self.state = 'WAITING'
                else:
                    rospy.logwarn("Failed to hand over object. Retrying...")
            else:
                rospy.logwarn("Failed to navigate back to user. Retrying...")
        except rospy.ServiceException as e:
            rospy.logerr(f"Service call failed: {e}")

    def return_to_charging(self):
        try:
            response = self.navigation("charging_station")
            if response.success:
                rospy.loginfo("Returned to charging station.")
                self.state = 'WAITING'
            else:
                rospy.logwarn("Failed to return to charging station. Retrying...")
        except rospy.ServiceException as e:
            rospy.logerr(f"Service call failed: {e}")

if __name__ == "__main__":
    try:
        MasterNode()
    except rospy.ROSInterruptException:
        pass
