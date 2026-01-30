; Auto-generated. Do not edit!


(cl:in-package people_finder-srv)


;//! \htmlinclude NavigateTo-request.msg.html

(cl:defclass <NavigateTo-request> (roslisp-msg-protocol:ros-message)
  ((goal
    :reader goal
    :initarg :goal
    :type cl:string
    :initform ""))
)

(cl:defclass NavigateTo-request (<NavigateTo-request>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <NavigateTo-request>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'NavigateTo-request)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name people_finder-srv:<NavigateTo-request> is deprecated: use people_finder-srv:NavigateTo-request instead.")))

(cl:ensure-generic-function 'goal-val :lambda-list '(m))
(cl:defmethod goal-val ((m <NavigateTo-request>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader people_finder-srv:goal-val is deprecated.  Use people_finder-srv:goal instead.")
  (goal m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <NavigateTo-request>) ostream)
  "Serializes a message object of type '<NavigateTo-request>"
  (cl:let ((__ros_str_len (cl:length (cl:slot-value msg 'goal))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_str_len) ostream))
  (cl:map cl:nil #'(cl:lambda (c) (cl:write-byte (cl:char-code c) ostream)) (cl:slot-value msg 'goal))
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <NavigateTo-request>) istream)
  "Deserializes a message object of type '<NavigateTo-request>"
    (cl:let ((__ros_str_len 0))
      (cl:setf (cl:ldb (cl:byte 8 0) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'goal) (cl:make-string __ros_str_len))
      (cl:dotimes (__ros_str_idx __ros_str_len msg)
        (cl:setf (cl:char (cl:slot-value msg 'goal) __ros_str_idx) (cl:code-char (cl:read-byte istream)))))
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<NavigateTo-request>)))
  "Returns string type for a service object of type '<NavigateTo-request>"
  "people_finder/NavigateToRequest")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'NavigateTo-request)))
  "Returns string type for a service object of type 'NavigateTo-request"
  "people_finder/NavigateToRequest")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<NavigateTo-request>)))
  "Returns md5sum for a message object of type '<NavigateTo-request>"
  "3131084dd6e8f576e0dae78f929a00a5")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'NavigateTo-request)))
  "Returns md5sum for a message object of type 'NavigateTo-request"
  "3131084dd6e8f576e0dae78f929a00a5")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<NavigateTo-request>)))
  "Returns full string definition for message of type '<NavigateTo-request>"
  (cl:format cl:nil "string goal~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'NavigateTo-request)))
  "Returns full string definition for message of type 'NavigateTo-request"
  (cl:format cl:nil "string goal~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <NavigateTo-request>))
  (cl:+ 0
     4 (cl:length (cl:slot-value msg 'goal))
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <NavigateTo-request>))
  "Converts a ROS message object to a list"
  (cl:list 'NavigateTo-request
    (cl:cons ':goal (goal msg))
))
;//! \htmlinclude NavigateTo-response.msg.html

(cl:defclass <NavigateTo-response> (roslisp-msg-protocol:ros-message)
  ((success
    :reader success
    :initarg :success
    :type cl:boolean
    :initform cl:nil))
)

(cl:defclass NavigateTo-response (<NavigateTo-response>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <NavigateTo-response>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'NavigateTo-response)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name people_finder-srv:<NavigateTo-response> is deprecated: use people_finder-srv:NavigateTo-response instead.")))

(cl:ensure-generic-function 'success-val :lambda-list '(m))
(cl:defmethod success-val ((m <NavigateTo-response>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader people_finder-srv:success-val is deprecated.  Use people_finder-srv:success instead.")
  (success m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <NavigateTo-response>) ostream)
  "Serializes a message object of type '<NavigateTo-response>"
  (cl:write-byte (cl:ldb (cl:byte 8 0) (cl:if (cl:slot-value msg 'success) 1 0)) ostream)
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <NavigateTo-response>) istream)
  "Deserializes a message object of type '<NavigateTo-response>"
    (cl:setf (cl:slot-value msg 'success) (cl:not (cl:zerop (cl:read-byte istream))))
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<NavigateTo-response>)))
  "Returns string type for a service object of type '<NavigateTo-response>"
  "people_finder/NavigateToResponse")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'NavigateTo-response)))
  "Returns string type for a service object of type 'NavigateTo-response"
  "people_finder/NavigateToResponse")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<NavigateTo-response>)))
  "Returns md5sum for a message object of type '<NavigateTo-response>"
  "3131084dd6e8f576e0dae78f929a00a5")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'NavigateTo-response)))
  "Returns md5sum for a message object of type 'NavigateTo-response"
  "3131084dd6e8f576e0dae78f929a00a5")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<NavigateTo-response>)))
  "Returns full string definition for message of type '<NavigateTo-response>"
  (cl:format cl:nil "bool success   # Ritorna true se il goal è stato raggiunto~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'NavigateTo-response)))
  "Returns full string definition for message of type 'NavigateTo-response"
  (cl:format cl:nil "bool success   # Ritorna true se il goal è stato raggiunto~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <NavigateTo-response>))
  (cl:+ 0
     1
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <NavigateTo-response>))
  "Converts a ROS message object to a list"
  (cl:list 'NavigateTo-response
    (cl:cons ':success (success msg))
))
(cl:defmethod roslisp-msg-protocol:service-request-type ((msg (cl:eql 'NavigateTo)))
  'NavigateTo-request)
(cl:defmethod roslisp-msg-protocol:service-response-type ((msg (cl:eql 'NavigateTo)))
  'NavigateTo-response)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'NavigateTo)))
  "Returns string type for a service object of type '<NavigateTo>"
  "people_finder/NavigateTo")