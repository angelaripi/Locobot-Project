; Auto-generated. Do not edit!


(cl:in-package app_communication-srv)


;//! \htmlinclude GetUserMessage-request.msg.html

(cl:defclass <GetUserMessage-request> (roslisp-msg-protocol:ros-message)
  ()
)

(cl:defclass GetUserMessage-request (<GetUserMessage-request>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <GetUserMessage-request>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'GetUserMessage-request)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name app_communication-srv:<GetUserMessage-request> is deprecated: use app_communication-srv:GetUserMessage-request instead.")))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <GetUserMessage-request>) ostream)
  "Serializes a message object of type '<GetUserMessage-request>"
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <GetUserMessage-request>) istream)
  "Deserializes a message object of type '<GetUserMessage-request>"
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<GetUserMessage-request>)))
  "Returns string type for a service object of type '<GetUserMessage-request>"
  "app_communication/GetUserMessageRequest")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'GetUserMessage-request)))
  "Returns string type for a service object of type 'GetUserMessage-request"
  "app_communication/GetUserMessageRequest")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<GetUserMessage-request>)))
  "Returns md5sum for a message object of type '<GetUserMessage-request>"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'GetUserMessage-request)))
  "Returns md5sum for a message object of type 'GetUserMessage-request"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<GetUserMessage-request>)))
  "Returns full string definition for message of type '<GetUserMessage-request>"
  (cl:format cl:nil "~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'GetUserMessage-request)))
  "Returns full string definition for message of type 'GetUserMessage-request"
  (cl:format cl:nil "~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <GetUserMessage-request>))
  (cl:+ 0
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <GetUserMessage-request>))
  "Converts a ROS message object to a list"
  (cl:list 'GetUserMessage-request
))
;//! \htmlinclude GetUserMessage-response.msg.html

(cl:defclass <GetUserMessage-response> (roslisp-msg-protocol:ros-message)
  ((user_request
    :reader user_request
    :initarg :user_request
    :type cl:string
    :initform ""))
)

(cl:defclass GetUserMessage-response (<GetUserMessage-response>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <GetUserMessage-response>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'GetUserMessage-response)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name app_communication-srv:<GetUserMessage-response> is deprecated: use app_communication-srv:GetUserMessage-response instead.")))

(cl:ensure-generic-function 'user_request-val :lambda-list '(m))
(cl:defmethod user_request-val ((m <GetUserMessage-response>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader app_communication-srv:user_request-val is deprecated.  Use app_communication-srv:user_request instead.")
  (user_request m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <GetUserMessage-response>) ostream)
  "Serializes a message object of type '<GetUserMessage-response>"
  (cl:let ((__ros_str_len (cl:length (cl:slot-value msg 'user_request))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_str_len) ostream))
  (cl:map cl:nil #'(cl:lambda (c) (cl:write-byte (cl:char-code c) ostream)) (cl:slot-value msg 'user_request))
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <GetUserMessage-response>) istream)
  "Deserializes a message object of type '<GetUserMessage-response>"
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
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<GetUserMessage-response>)))
  "Returns string type for a service object of type '<GetUserMessage-response>"
  "app_communication/GetUserMessageResponse")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'GetUserMessage-response)))
  "Returns string type for a service object of type 'GetUserMessage-response"
  "app_communication/GetUserMessageResponse")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<GetUserMessage-response>)))
  "Returns md5sum for a message object of type '<GetUserMessage-response>"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'GetUserMessage-response)))
  "Returns md5sum for a message object of type 'GetUserMessage-response"
  "2b3a30cd407d02dbc70a0e0317939ad3")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<GetUserMessage-response>)))
  "Returns full string definition for message of type '<GetUserMessage-response>"
  (cl:format cl:nil "string user_request  # Risposta del servizio con il messaggio ~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'GetUserMessage-response)))
  "Returns full string definition for message of type 'GetUserMessage-response"
  (cl:format cl:nil "string user_request  # Risposta del servizio con il messaggio ~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <GetUserMessage-response>))
  (cl:+ 0
     4 (cl:length (cl:slot-value msg 'user_request))
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <GetUserMessage-response>))
  "Converts a ROS message object to a list"
  (cl:list 'GetUserMessage-response
    (cl:cons ':user_request (user_request msg))
))
(cl:defmethod roslisp-msg-protocol:service-request-type ((msg (cl:eql 'GetUserMessage)))
  'GetUserMessage-request)
(cl:defmethod roslisp-msg-protocol:service-response-type ((msg (cl:eql 'GetUserMessage)))
  'GetUserMessage-response)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'GetUserMessage)))
  "Returns string type for a service object of type '<GetUserMessage>"
  "app_communication/GetUserMessage")