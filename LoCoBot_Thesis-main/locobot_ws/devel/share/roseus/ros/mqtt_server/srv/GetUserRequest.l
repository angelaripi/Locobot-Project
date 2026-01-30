;; Auto-generated. Do not edit!


(when (boundp 'mqtt_server::GetUserRequest)
  (if (not (find-package "MQTT_SERVER"))
    (make-package "MQTT_SERVER"))
  (shadow 'GetUserRequest (find-package "MQTT_SERVER")))
(unless (find-package "MQTT_SERVER::GETUSERREQUEST")
  (make-package "MQTT_SERVER::GETUSERREQUEST"))
(unless (find-package "MQTT_SERVER::GETUSERREQUESTREQUEST")
  (make-package "MQTT_SERVER::GETUSERREQUESTREQUEST"))
(unless (find-package "MQTT_SERVER::GETUSERREQUESTRESPONSE")
  (make-package "MQTT_SERVER::GETUSERREQUESTRESPONSE"))

(in-package "ROS")





(defclass mqtt_server::GetUserRequestRequest
  :super ros::object
  :slots ())

(defmethod mqtt_server::GetUserRequestRequest
  (:init
   (&key
    )
   (send-super :init)
   self)
  (:serialization-length
   ()
   (+
    0
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;;
   self)
  )

(defclass mqtt_server::GetUserRequestResponse
  :super ros::object
  :slots (_user_request ))

(defmethod mqtt_server::GetUserRequestResponse
  (:init
   (&key
    ((:user_request __user_request) "")
    )
   (send-super :init)
   (setq _user_request (string __user_request))
   self)
  (:user_request
   (&optional __user_request)
   (if __user_request (setq _user_request __user_request)) _user_request)
  (:serialization-length
   ()
   (+
    ;; string _user_request
    4 (length _user_request)
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; string _user_request
       (write-long (length _user_request) s) (princ _user_request s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; string _user_request
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _user_request (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;;
   self)
  )

(defclass mqtt_server::GetUserRequest
  :super ros::object
  :slots ())

(setf (get mqtt_server::GetUserRequest :md5sum-) "2b3a30cd407d02dbc70a0e0317939ad3")
(setf (get mqtt_server::GetUserRequest :datatype-) "mqtt_server/GetUserRequest")
(setf (get mqtt_server::GetUserRequest :request) mqtt_server::GetUserRequestRequest)
(setf (get mqtt_server::GetUserRequest :response) mqtt_server::GetUserRequestResponse)

(defmethod mqtt_server::GetUserRequestRequest
  (:response () (instance mqtt_server::GetUserRequestResponse :init)))

(setf (get mqtt_server::GetUserRequestRequest :md5sum-) "2b3a30cd407d02dbc70a0e0317939ad3")
(setf (get mqtt_server::GetUserRequestRequest :datatype-) "mqtt_server/GetUserRequestRequest")
(setf (get mqtt_server::GetUserRequestRequest :definition-)
      "---
string user_request  # Risposta del servizio con il messaggio 

")

(setf (get mqtt_server::GetUserRequestResponse :md5sum-) "2b3a30cd407d02dbc70a0e0317939ad3")
(setf (get mqtt_server::GetUserRequestResponse :datatype-) "mqtt_server/GetUserRequestResponse")
(setf (get mqtt_server::GetUserRequestResponse :definition-)
      "---
string user_request  # Risposta del servizio con il messaggio 

")



(provide :mqtt_server/GetUserRequest "2b3a30cd407d02dbc70a0e0317939ad3")


