; Auto-generated. Do not edit!


(cl:in-package grasping-srv)


;//! \htmlinclude FindAndGraspObject-request.msg.html

(cl:defclass <FindAndGraspObject-request> (roslisp-msg-protocol:ros-message)
  ((target_object_class
    :reader target_object_class
    :initarg :target_object_class
    :type cl:integer
    :initform 0))
)

(cl:defclass FindAndGraspObject-request (<FindAndGraspObject-request>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <FindAndGraspObject-request>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'FindAndGraspObject-request)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name grasping-srv:<FindAndGraspObject-request> is deprecated: use grasping-srv:FindAndGraspObject-request instead.")))

(cl:ensure-generic-function 'target_object_class-val :lambda-list '(m))
(cl:defmethod target_object_class-val ((m <FindAndGraspObject-request>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader grasping-srv:target_object_class-val is deprecated.  Use grasping-srv:target_object_class instead.")
  (target_object_class m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <FindAndGraspObject-request>) ostream)
  "Serializes a message object of type '<FindAndGraspObject-request>"
  (cl:let* ((signed (cl:slot-value msg 'target_object_class)) (unsigned (cl:if (cl:< signed 0) (cl:+ signed 4294967296) signed)))
    (cl:write-byte (cl:ldb (cl:byte 8 0) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) unsigned) ostream)
    )
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <FindAndGraspObject-request>) istream)
  "Deserializes a message object of type '<FindAndGraspObject-request>"
    (cl:let ((unsigned 0))
      (cl:setf (cl:ldb (cl:byte 8 0) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) unsigned) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'target_object_class) (cl:if (cl:< unsigned 2147483648) unsigned (cl:- unsigned 4294967296))))
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<FindAndGraspObject-request>)))
  "Returns string type for a service object of type '<FindAndGraspObject-request>"
  "grasping/FindAndGraspObjectRequest")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'FindAndGraspObject-request)))
  "Returns string type for a service object of type 'FindAndGraspObject-request"
  "grasping/FindAndGraspObjectRequest")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<FindAndGraspObject-request>)))
  "Returns md5sum for a message object of type '<FindAndGraspObject-request>"
  "9a0702941a717c0bb503e2c20e9f30e0")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'FindAndGraspObject-request)))
  "Returns md5sum for a message object of type 'FindAndGraspObject-request"
  "9a0702941a717c0bb503e2c20e9f30e0")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<FindAndGraspObject-request>)))
  "Returns full string definition for message of type '<FindAndGraspObject-request>"
  (cl:format cl:nil "int32 target_object_class~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'FindAndGraspObject-request)))
  "Returns full string definition for message of type 'FindAndGraspObject-request"
  (cl:format cl:nil "int32 target_object_class~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <FindAndGraspObject-request>))
  (cl:+ 0
     4
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <FindAndGraspObject-request>))
  "Converts a ROS message object to a list"
  (cl:list 'FindAndGraspObject-request
    (cl:cons ':target_object_class (target_object_class msg))
))
;//! \htmlinclude FindAndGraspObject-response.msg.html

(cl:defclass <FindAndGraspObject-response> (roslisp-msg-protocol:ros-message)
  ((success
    :reader success
    :initarg :success
    :type cl:boolean
    :initform cl:nil))
)

(cl:defclass FindAndGraspObject-response (<FindAndGraspObject-response>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <FindAndGraspObject-response>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'FindAndGraspObject-response)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name grasping-srv:<FindAndGraspObject-response> is deprecated: use grasping-srv:FindAndGraspObject-response instead.")))

(cl:ensure-generic-function 'success-val :lambda-list '(m))
(cl:defmethod success-val ((m <FindAndGraspObject-response>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader grasping-srv:success-val is deprecated.  Use grasping-srv:success instead.")
  (success m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <FindAndGraspObject-response>) ostream)
  "Serializes a message object of type '<FindAndGraspObject-response>"
  (cl:write-byte (cl:ldb (cl:byte 8 0) (cl:if (cl:slot-value msg 'success) 1 0)) ostream)
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <FindAndGraspObject-response>) istream)
  "Deserializes a message object of type '<FindAndGraspObject-response>"
    (cl:setf (cl:slot-value msg 'success) (cl:not (cl:zerop (cl:read-byte istream))))
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<FindAndGraspObject-response>)))
  "Returns string type for a service object of type '<FindAndGraspObject-response>"
  "grasping/FindAndGraspObjectResponse")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'FindAndGraspObject-response)))
  "Returns string type for a service object of type 'FindAndGraspObject-response"
  "grasping/FindAndGraspObjectResponse")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<FindAndGraspObject-response>)))
  "Returns md5sum for a message object of type '<FindAndGraspObject-response>"
  "9a0702941a717c0bb503e2c20e9f30e0")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'FindAndGraspObject-response)))
  "Returns md5sum for a message object of type 'FindAndGraspObject-response"
  "9a0702941a717c0bb503e2c20e9f30e0")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<FindAndGraspObject-response>)))
  "Returns full string definition for message of type '<FindAndGraspObject-response>"
  (cl:format cl:nil "bool success~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'FindAndGraspObject-response)))
  "Returns full string definition for message of type 'FindAndGraspObject-response"
  (cl:format cl:nil "bool success~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <FindAndGraspObject-response>))
  (cl:+ 0
     1
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <FindAndGraspObject-response>))
  "Converts a ROS message object to a list"
  (cl:list 'FindAndGraspObject-response
    (cl:cons ':success (success msg))
))
(cl:defmethod roslisp-msg-protocol:service-request-type ((msg (cl:eql 'FindAndGraspObject)))
  'FindAndGraspObject-request)
(cl:defmethod roslisp-msg-protocol:service-response-type ((msg (cl:eql 'FindAndGraspObject)))
  'FindAndGraspObject-response)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'FindAndGraspObject)))
  "Returns string type for a service object of type '<FindAndGraspObject>"
  "grasping/FindAndGraspObject")