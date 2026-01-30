; Auto-generated. Do not edit!


(cl:in-package mqtt_server-srv)


;//! \htmlinclude GetUserRequest-request.msg.html

(cl:defclass <GetUserRequest-request> (roslisp-msg-protocol:ros-message)
  ()
)

(cl:defclass GetUserRequest-request (<GetUserRequest-request>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <GetUserRequest-request>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'GetUserRequest-request)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name mqtt_server-srv:<GetUserRequest-request> is deprecated: use mqtt_server-srv:GetUserRequest-request instead.")))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <GetUserRequest-request>) ostream)
  "Serializes a message object of type '<GetUserRequest-request>"
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <GetUserRequest-request>) istream)
  "Deserializes a message object of type '<GetUserRequest-request>"
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<GetUserRequest-request>)))
  "Returns string type for a service object of type '<GetUserRequest-request>"
  "mqtt_server/GetUserRequestRequest")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'GetUserRequest-request)))
  "Returns string type for a service object of type 'GetUserRequest-request"
  "mqtt_server/GetUserRequestRequest")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<GetUserRequest-request>)))
  "Returns md5sum for a message object of type '<GetUserRequest-request>"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'GetUserRequest-request)))
  "Returns md5sum for a message object of type 'GetUserRequest-request"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<GetUserRequest-request>)))
  "Returns full string definition for message of type '<GetUserRequest-request>"
  (cl:format cl:nil "~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'GetUserRequest-request)))
  "Returns full string definition for message of type 'GetUserRequest-request"
  (cl:format cl:nil "~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <GetUserRequest-request>))
  (cl:+ 0
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <GetUserRequest-request>))
  "Converts a ROS message object to a list"
  (cl:list 'GetUserRequest-request
))
;//! \htmlinclude GetUserRequest-response.msg.html

(cl:defclass <GetUserRequest-response> (roslisp-msg-protocol:ros-message)
  ((user_request
    :reader user_request
    :initarg :user_request
    :type cl:string
    :initform ""))
)

(cl:defclass GetUserRequest-response (<GetUserRequest-response>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <GetUserRequest-response>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'GetUserRequest-response)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name mqtt_server-srv:<GetUserRequest-response> is deprecated: use mqtt_server-srv:GetUserRequest-response instead.")))

(cl:ensure-generic-function 'user_request-val :lambda-list '(m))
(cl:defmethod user_request-val ((m <GetUserRequest-response>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader mqtt_server-srv:user_request-val is deprecated.  Use mqtt_server-srv:user_request instead.")
  (user_request m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <GetUserRequest-response>) ostream)
  "Serializes a message object of type '<GetUserRequest-response>"
  (cl:let ((__ros_str_len (cl:length (cl:slot-value msg 'user_request))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_str_len) ostream))
  (cl:map cl:nil #'(cl:lambda (c) (cl:write-byte (cl:char-code c) ostream)) (cl:slot-value msg 'user_request))
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <GetUserRequest-response>) istream)
  "Deserializes a message object of type '<GetUserRequest-response>"
    (cl:let ((__ros_str_len 0))
      (cl:setf (cl:ldb (cl:byte 8 0) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'user_request) (cl:make-string __ros_str_len))
      (cl:dotimes (__ros_str_idx __ros_str_len msg)
        (cl:setf (cl:char (cl:slot-value msg 'user_request) __ros_str_idx) (cl:code-char (cl:read-byte istream)))))
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<GetUserRequest-response>)))
  "Returns string type for a service object of type '<GetUserRequest-response>"
  "mqtt_server/GetUserRequestResponse")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'GetUserRequest-response)))
  "Returns string type for a service object of type 'GetUserRequest-response"
  "mqtt_server/GetUserRequestResponse")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<GetUserRequest-response>)))
  "Returns md5sum for a message object of type '<GetUserRequest-response>"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'GetUserRequest-response)))
  "Returns md5sum for a message object of type 'GetUserRequest-response"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<GetUserRequest-response>)))
  "Returns full string definition for message of type '<GetUserRequest-response>"
  (cl:format cl:nil "string user_request  # Risposta del servizio con il messaggio ~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'GetUserRequest-response)))
  "Returns full string definition for message of type 'GetUserRequest-response"
  (cl:format cl:nil "string user_request  # Risposta del servizio con il messaggio ~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <GetUserRequest-response>))
  (cl:+ 0
     4 (cl:length (cl:slot-value msg 'user_request))
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <GetUserRequest-response>))
  "Converts a ROS message object to a list"
  (cl:list 'GetUserRequest-response
    (cl:cons ':user_request (user_request msg))
))
(cl:defmethod roslisp-msg-protocol:service-request-type ((msg (cl:eql 'GetUserRequest)))
  'GetUserRequest-request)
(cl:defmethod roslisp-msg-protocol:service-response-type ((msg (cl:eql 'GetUserRequest)))
  'GetUserRequest-response)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'GetUserRequest)))
  "Returns string type for a service object of type '<GetUserRequest>"
  "mqtt_server/GetUserRequest")