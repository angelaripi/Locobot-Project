#!/usr/bin/env python3

import rospy
import actionlib
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
from geometry_msgs.msg import Pose, Point, Quaternion, PoseWithCovarianceStamped
from people_finder.srv import NavigateTo, NavigateToResponse
import math

# Variabile globale per tracciare la posizione corrente del robot
current_robot_pose = None

# Callback per aggiornare la posizione corrente del robot
def localization_pose_callback(msg):
    global current_robot_pose
    current_robot_pose = msg.pose.pose.position

# Funzione per normalizzare un quaternion
def normalize_quaternion(q):
    norm = math.sqrt(q.x**2 + q.y**2 + q.z**2 + q.w**2)
    return Quaternion(q.x / norm, q.y / norm, q.z / norm, q.w / norm)

def goal_position(goal):
    # Definisci le posizioni e gli orientamenti con quaternion normalizzati
    user_pose = Point(2.5, -2.5, 0.0)
    user_orientation = normalize_quaternion(Quaternion(0.0, 0.0, -0.08, 1.0))

    charge_station_pose = Point(0.22, 0.12, 0.0)
    charge_station_orientation = normalize_quaternion(Quaternion(0.0, 0.0, -0.14, 1.0))

    # cabinet_pose = Point(1.5, -2.77, 0.0)
    # cabinet_orientation = normalize_quaternion(Quaternion(0.0, 0.0, -0.75, 0.65))
    cabinet_pose = Point(1.5, -2.67, 0.0)
    cabinet_orientation = normalize_quaternion(Quaternion(0.0, 0.0, -0.74, 0.66))

    if goal == "user":
        return user_pose, user_orientation
    elif goal == "charging_station":
        return charge_station_pose, charge_station_orientation
    elif goal == "cabinet":
        return cabinet_pose, cabinet_orientation
    else:
        return None, None

def is_within_tolerance(robot_pose, goal_pose, tolerance=0.2):
    """
    Controlla se il robot è entro una certa tolleranza dal goal.
    """
    distance = math.sqrt(
        (robot_pose.x - goal_pose.x)**2 + (robot_pose.y - goal_pose.y)**2
    )
    rospy.loginfo(f"Distanza dal goal: {distance}, tolleranza: {tolerance}")
    return distance <= tolerance

def move_to_goal(target_goal):
    rospy.logerr("SONO A MOVE_TO_GOAL")
    client = actionlib.SimpleActionClient('/locobot/move_base', MoveBaseAction)
    rospy.logerr("CLIENT CREATO")
    client.wait_for_server()
    rospy.logerr("HO ASPETTATO PER IL SERVER")

    move_base_goal = MoveBaseGoal()
    move_base_goal.target_pose.header.frame_id = "map"
    move_base_goal.target_pose.header.stamp = rospy.Time.now()

    pos, quat = goal_position(target_goal)
    if pos is None or quat is None:
        rospy.logerr("Goal non valido: %s", target_goal)
        return False

    move_base_goal.target_pose.pose = Pose(pos, quat)

    # Invia il goal
    client.send_goal(move_base_goal)

    # Attendi fino a quando il goal non viene raggiunto o fallisce
    client.wait_for_result()

    # Usa la variabile globale current_robot_pose per la posizione finale
    if current_robot_pose is None:
        rospy.logerr("Non è possibile ottenere la posizione finale del robot.")
        return False

    # Verifica se il robot è entro la tolleranza della posizione
    if is_within_tolerance(current_robot_pose, pos):
        rospy.loginfo("IL ROBOT È ARRIVATO DENTRO LA TOLLERANZA PREVISTA!")
        return True
    else:
        rospy.loginfo("IL ROBOT NON È RIUSCITO A RAGGIUNGERE IL GOAL!")
        return False

def handle_navigate_to_point(req):
    rospy.loginfo("RICHIESTA RICEVUTA: (%s)", req.goal)
    
    # Invia il goal al robot
    success = move_to_goal(req.goal)

    # Ritorna il successo dell'operazione
    return NavigateToResponse(success)

def navigation_service():
    rospy.init_node('navigate_service_node')

    # Sottoscrizione al topic di localizzazione di RTAB-Map
    rospy.Subscriber('/locobot/rtabmap/localization_pose', PoseWithCovarianceStamped, localization_pose_callback)

    service = rospy.Service('navigate_to_point', NavigateTo, handle_navigate_to_point)
    rospy.loginfo("Servizio di navigazione pronto")
    rospy.spin()

if __name__ == '__main__':
    try:
        navigation_service()
    except rospy.ROSInterruptException:
        pass
