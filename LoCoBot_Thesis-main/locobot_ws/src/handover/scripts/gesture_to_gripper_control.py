#!/usr/bin/env python3

import rospy
import mediapipe as mp
from sensor_msgs.msg import Image, CameraInfo
from cv_bridge import CvBridge, CvBridgeError
import cv2
from std_msgs.msg import Bool
from interbotix_xs_msgs.msg import JointSingleCommand, JointGroupCommand  # Importa i messaggi necessari

class GestureRecognitionNode:
    def __init__(self):
        rospy.init_node('gesture_recognition_node', anonymous=True)

        # Inizializza CvBridge
        self.bridge = CvBridge()

        # Subscribers per immagini dalla telecamera
        self.image_sub = rospy.Subscriber('/locobot/camera/color/image_raw', Image, self.image_callback)
        self.camera_info_sub = rospy.Subscriber('/locobot/camera/color/camera_info', CameraInfo, self.camera_info_callback)

        # Publisher per il comando del gripper
        self.gripper_pub = rospy.Publisher('/locobot/commands/joint_single', JointSingleCommand, queue_size=10)

        # Publisher per il comando del braccio
        self.arm_pub = rospy.Publisher('/locobot/commands/joint_group', JointGroupCommand, queue_size=10)

        # Publisher per l'indicazione che l'handover è completato
        self.handover_complete_pub = rospy.Publisher('/handover_completed', Bool, queue_size=10)


        # MediaPipe: Configura il GestureRecognizer
        # base_options = mp.tasks.BaseOptions(model_asset_path='gesture_recognizer.task') #se lanciato da linea di comando
        base_options = mp.tasks.BaseOptions(model_asset_path='/home/locobot/LoCoBot_Thesis/locobot_ws/gesture_recognizer.task')
        options = mp.tasks.vision.GestureRecognizerOptions(base_options=base_options)
        self.recognizer = mp.tasks.vision.GestureRecognizer.create_from_options(options)
        
        self.camera_info = None

        # Posiziona inizialmente il braccio
        rospy.sleep(1)  # Assicura che i publisher siano pronti

        self.move_arm([0.0, 0.0, 0.0, 0.0, 0.0, 0.0])

    def image_callback(self, msg):
        try:
            # Converti l'immagine ROS in un formato OpenCV
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")

            # Converti l'immagine in formato mediapipe
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv_image)

            # Riconosci il gesto nell'immagine
            recognition_result = self.recognizer.recognize(mp_image)

            # Elabora i risultati del riconoscimento dei gesti
            if recognition_result.gestures:
                top_gesture = recognition_result.gestures[0][0]
                rospy.loginfo(f"Gesto riconosciuto: {top_gesture.category_name} con confidenza {top_gesture.score:.2f}")

                # Controlla se il gesto è "Thumb_Up" e apri il gripper
                if top_gesture.category_name == "Thumb_Up":
                    self.open_gripper()

        except CvBridgeError as e:
            rospy.logerr(f"Errore nella conversione dell'immagine: {e}")

    def open_gripper(self):
        """Funzione per aprire il gripper quando viene rilevato 'Thumb_Up'."""
        gripper_command = JointSingleCommand()
        gripper_command.name = 'gripper'
        gripper_command.cmd = 1.0  # Imposta il comando per aprire il gripper

        rospy.loginfo("Aprendo il gripper...")
        self.gripper_pub.publish(gripper_command)  # Pubblica il comando sul topic

        # Dopo aver aperto il gripper, muovi il braccio a una nuova posizione
        rospy.sleep(1)
        self.move_arm([0.0, -1.1, 1.55, 0.0, 0.5, 0.0])
        self.handover_complete_pub.publish(True)

    def move_arm(self, cmd):
        """
        Funzione generica per muovere il braccio a una posizione specifica.

        :param cmd: Lista delle posizioni target per ciascun giunto del braccio.
        """
        arm_command = JointGroupCommand()
        arm_command.name = 'arm'
        arm_command.cmd = cmd  # Posizione target per ogni giunto del braccio

        rospy.loginfo(f"Muovendo il braccio alla posizione: {cmd}")
        self.arm_pub.publish(arm_command)  # Pubblica il comando sul topic

    def camera_info_callback(self, msg):
        self.camera_info = msg

if __name__ == '__main__':
    try:
        GestureRecognitionNode()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass
