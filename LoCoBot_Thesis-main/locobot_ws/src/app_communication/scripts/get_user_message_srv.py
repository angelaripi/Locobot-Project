#!/usr/bin/env python3

import rospy
from app_communication.srv import GetUserMessage, GetUserMessageResponse
from app_manager import MQTTListener
import threading

def handle_get_user_request(req):
    # Usa l'istanza del listener per ottenere l'ultimo messaggio tradotto
    request = listener.object_translate()
    rospy.loginfo(f"Sending translated message: {request}")
    return GetUserMessageResponse(request)

if __name__ == "__main__":
    rospy.init_node('get_user_request_service')
    
    # Crea un'istanza del listener MQTT
    listener = MQTTListener()
    
    # Avvia il listener in un thread separato
    rospy.loginfo("Starting MQTT listener...")
    listener_thread = threading.Thread(target=listener.start)
    listener_thread.start()

    # Crea il server del servizio
    service = rospy.Service('get_user_request', GetUserMessage, handle_get_user_request)
    rospy.loginfo("Service server for getting translated messages is ready.")
    
    rospy.spin()
