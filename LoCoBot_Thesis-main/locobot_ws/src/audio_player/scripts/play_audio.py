#!/usr/bin/env python3
import rospy
from std_msgs.msg import String
from playsound import playsound

def callback(message):
    audio_path = message.data
    rospy.loginfo("Playing audio file: {audio_path}")
    try:
        playsound(audio_path)
    except Exception as e:
        rospy.logerr("Error playing audio file: {e}")

def audio_player_node():
    rospy.init_node('audio_player_node')
    rospy.Subscriber("audio_playback_topic", String, callback)
    rospy.spin()

if __name__ == '__main__':
    audio_player_node()

    #rostopic pub \audio_playback_topic std_msgs/String "./audio_file/hello.wav"
