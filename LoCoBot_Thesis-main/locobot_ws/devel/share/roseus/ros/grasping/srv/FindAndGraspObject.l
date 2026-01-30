;; Auto-generated. Do not edit!


(when (boundp 'grasping::FindAndGraspObject)
  (if (not (find-package "GRASPING"))
    (make-package "GRASPING"))
  (shadow 'FindAndGraspObject (find-package "GRASPING")))
(unless (find-package "GRASPING::FINDANDGRASPOBJECT")
  (make-package "GRASPING::FINDANDGRASPOBJECT"))
(unless (find-package "GRASPING::FINDANDGRASPOBJECTREQUEST")
  (make-package "GRASPING::FINDANDGRASPOBJECTREQUEST"))
(unless (find-package "GRASPING::FINDANDGRASPOBJECTRESPONSE")
  (make-package "GRASPING::FINDANDGRASPOBJECTRESPONSE"))

(in-package "ROS")





(defclass grasping::FindAndGraspObjectRequest
  :super ros::object
  :slots (_target_object_class ))

(defmethod grasping::FindAndGraspObjectRequest
  (:init
   (&key
    ((:target_object_class __target_object_class) 0)
    )
   (send-super :init)
   (setq _target_object_class (round __target_object_class))
   self)
  (:target_object_class
   (&optional __target_object_class)
   (if __target_object_class (setq _target_object_class __target_object_class)) _target_object_class)
  (:serialization-length
   ()
   (+
    ;; int32 _target_object_class
    4
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; int32 _target_object_class
       (write-long _target_object_class s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; int32 _target_object_class
     (setq _target_object_class (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;;
   self)
  )

(defclass grasping::FindAndGraspObjectResponse
  :super ros::object
  :slots (_success ))

(defmethod grasping::FindAndGraspObjectResponse
  (:init
   (&key
    ((:success __success) nil)
    )
   (send-super :init)
   (setq _success __success)
   self)
  (:success
   (&optional (__success :null))
   (if (not (eq __success :null)) (setq _success __success)) _success)
  (:serialization-length
   ()
   (+
    ;; bool _success
    1
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; bool _success
       (if _success (write-byte -1 s) (write-byte 0 s))
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; bool _success
     (setq _success (not (= 0 (sys::peek buf ptr- :char)))) (incf ptr- 1)
   ;;
   self)
  )

(defclass grasping::FindAndGraspObject
  :super ros::object
  :slots ())

(setf (get grasping::FindAndGraspObject :md5sum-) "9a0702941a717c0bb503e2c20e9f30e0")
(setf (get grasping::FindAndGraspObject :datatype-) "grasping/FindAndGraspObject")
(setf (get grasping::FindAndGraspObject :request) grasping::FindAndGraspObjectRequest)
(setf (get grasping::FindAndGraspObject :response) grasping::FindAndGraspObjectResponse)

(defmethod grasping::FindAndGraspObjectRequest
  (:response () (instance grasping::FindAndGraspObjectResponse :init)))

(setf (get grasping::FindAndGraspObjectRequest :md5sum-) "9a0702941a717c0bb503e2c20e9f30e0")
(setf (get grasping::FindAndGraspObjectRequest :datatype-) "grasping/FindAndGraspObjectRequest")
(setf (get grasping::FindAndGraspObjectRequest :definition-)
      "int32 target_object_class
---
bool success

")

(setf (get grasping::FindAndGraspObjectResponse :md5sum-) "9a0702941a717c0bb503e2c20e9f30e0")
(setf (get grasping::FindAndGraspObjectResponse :datatype-) "grasping/FindAndGraspObjectResponse")
(setf (get grasping::FindAndGraspObjectResponse :definition-)
      "int32 target_object_class
---
bool success

")



(provide :grasping/FindAndGraspObject "9a0702941a717c0bb503e2c20e9f30e0")


