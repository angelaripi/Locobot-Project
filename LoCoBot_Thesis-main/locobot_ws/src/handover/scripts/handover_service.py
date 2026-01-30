#!/usr/bin/env python3

import rospy
import subprocess
from std_srvs.srv import Trigger, TriggerResponse
from std_msgs.msg import Bool

# Variabile per tracciare lo stato dell'handover
handover_complete = False

def handle_launch_gripper_control(req):
    global handover_complete
    try:
        rospy.loginfo("Esegue il comando rosrun")
        subprocess.Popen(["rosrun", "handover", "gesture_to_gripper_control.py"])
        
        # Aspetta che l'handover sia completo
        rospy.loginfo("In attesa che l'handover sia completato...")
        rate = rospy.Rate(1)  # Controlla ogni secondo
        while not handover_complete:
            rospy.loginfo("Handover in corso...")
            rate.sleep()
        
        return TriggerResponse(success=True, message="Handover completato con successo")
    except Exception as e:
        return TriggerResponse(success=False, message="Errore durante l'avvio di gesture_to_gripper_control.py: " + str(e))

def handover_complete_callback(msg):
    global handover_complete
    handover_complete = msg.data
    rospy.loginfo(f"Ricevuto stato di handover completato: {handover_complete}")

def gripper_control_service():
    global handover_complete

    # Inizializza il nodo
    rospy.init_node('gripper_control_service')

    # Crea un subscriber per il topic '/handover_completed'
    rospy.Subscriber('/handover_completed', Bool, handover_complete_callback)

    # Definisci il service
    s = rospy.Service('launch_gripper_control', Trigger, handle_launch_gripper_control)

    rospy.loginfo("Ready to launch gesture_to_gripper_control.py")
    rospy.spin()

if __name__ == "__main__":
    gripper_control_service()
