#!/usr/bin/env python3

import rospy
from std_msgs.msg import String
import paho.mqtt.client as mqtt

class MQTTListener:
    def __init__(self, mqtt_broker="localhost", mqtt_port=1883, topic="connection/topic"):
        self.mqtt_broker = mqtt_broker
        self.mqtt_port = mqtt_port
        self.topic = topic
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.last_message = None  # Aggiunto attributo per memorizzare l'ultimo messaggio

    def on_connect(self, client, userdata, flags, rc):
        print("Connected with result code " + str(rc))
        self.client.subscribe(self.topic)

    def on_message(self, client, userdata, msg):
        self.last_message = str(msg.payload.decode("utf-8"))  # Aggiorna l'ultimo messaggio ricevuto
        print("Message received-> " + msg.topic + " " + self.last_message)
        translated_message = self.object_translate(self.last_message)
        print(f"Translated message: {translated_message}")

    def object_translate(self, msg=None):
        # Usa l'ultimo messaggio se nessun messaggio è passato alla funzione
        if msg is None:
            msg = self.last_message
        
        if msg == "knife":
            return "43"
        elif msg == "fork":
            return "42"
        elif msg == "spoon":
            return "44"
        elif msg == "scissor":
            return "76"
        elif msg == "remote":
            return "65"
        elif msg == "mouse":
            return "64"
        else:
            return msg

    def start(self):
        self.client.connect(self.mqtt_broker, self.mqtt_port, 60)
        self.client.loop_forever()

if __name__ == '__main__':
    try:
        listener = MQTTListener()
        listener.start()
    except rospy.ROSInterruptException:
        pass
