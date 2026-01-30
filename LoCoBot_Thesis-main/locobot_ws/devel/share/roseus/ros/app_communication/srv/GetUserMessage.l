;; Auto-generated. Do not edit!


(when (boundp 'app_communication::GetUserMessage)
  (if (not (find-package "APP_COMMUNICATION"))
    (make-package "APP_COMMUNICATION"))
  (shadow 'GetUserMessage (find-package "APP_COMMUNICATION")))
(unless (find-package "APP_COMMUNICATION::GETUSERMESSAGE")
  (make-package "APP_COMMUNICATION::GETUSERMESSAGE"))
(unless (find-package "APP_COMMUNICATION::GETUSERMESSAGEREQUEST")
  (make-package "APP_COMMUNICATION::GETUSERMESSAGEREQUEST"))
(unless (find-package "APP_COMMUNICATION::GETUSERMESSAGERESPONSE")
  (make-package "APP_COMMUNICATION::GETUSERMESSAGERESPONSE"))

(in-package "ROS")





(defclass app_communication::GetUserMessageRequest
  :super ros::object
  :slots ())

(defmethod app_communication::GetUserMessageRequest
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

(defclass app_communication::GetUserMessageResponse
  :super ros::object
  :slots (_user_request ))

(defmethod app_communication::GetUserMessageResponse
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

(defclass app_communication::GetUserMessage
  :super ros::object
  :slots ())

(setf (get app_communication::GetUserMessage :md5sum-) "2b3a30cd407d02dbc70a0e0317939ad3")
(setf (get app_communication::GetUserMessage :datatype-) "app_communication/GetUserMessage")
(setf (get app_communication::GetUserMessage :request) app_communication::GetUserMessageRequest)
(setf (get app_communication::GetUserMessage :response) app_communication::GetUserMessageResponse)

(defmethod app_communication::GetUserMessageRequest
  (:response () (instance app_communication::GetUserMessageResponse :init)))

(setf (get app_communication::GetUserMessageRequest :md5sum-) "2b3a30cd407d02dbc70a0e0317939ad3")
(setf (get app_communication::GetUserMessageRequest :datatype-) "app_communication/GetUserMessageRequest")
(setf (get app_communication::GetUserMessageRequest :definition-)
      "---
string user_request  # Risposta del servizio con il messaggio 
")

(setf (get app_communication::GetUserMessageResponse :md5sum-) "2b3a30cd407d02dbc70a0e0317939ad3")
(setf (get app_communication::GetUserMessageResponse :datatype-) "app_communication/GetUserMessageResponse")
(setf (get app_communication::GetUserMessageResponse :definition-)
      "---
string user_request  # Risposta del servizio con il messaggio 
")



(provide :app_communication/GetUserMessage "2b3a30cd407d02dbc70a0e0317939ad3")


