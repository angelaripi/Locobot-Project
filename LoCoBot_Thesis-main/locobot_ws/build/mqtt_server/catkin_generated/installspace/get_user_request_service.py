#!/usr/bin/env python3

import rospy
from mqtt_server.srv import GetUserRequest, GetUserRequestResponse
from mqtt_server.scripts.mqtt_manager import *
import threading

def handle_get_user_request(req):
    # Usa l'istanza del listener per ottenere l'ultimo messaggio tradotto
    request = listener.object_translate()
    rospy.loginfo(f"Sending translated message: {request}")
    return GetUserRequestResponse(request)

if __name__ == "__main__":
    rospy.init_node('get_user_request_service')
    
    # Crea un'istanza del listener MQTT
    listener = mqtt_manager.MQTTListener()
    
    # Avvia il listener in un thread separato
    rospy.loginfo("Starting MQTT listener...")
    listener_thread = threading.Thread(target=listener.start)
    listener_thread.start()

    # Crea il server del servizio
    service = rospy.Service('get_user_request', GetUserRequest, handle_get_user_request)
    rospy.loginfo("Service server for getting translated messages is ready.")
    
    rospy.spin()
