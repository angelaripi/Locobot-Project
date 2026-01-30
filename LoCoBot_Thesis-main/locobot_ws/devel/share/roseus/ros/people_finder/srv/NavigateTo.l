;; Auto-generated. Do not edit!


(when (boundp 'people_finder::NavigateTo)
  (if (not (find-package "PEOPLE_FINDER"))
    (make-package "PEOPLE_FINDER"))
  (shadow 'NavigateTo (find-package "PEOPLE_FINDER")))
(unless (find-package "PEOPLE_FINDER::NAVIGATETO")
  (make-package "PEOPLE_FINDER::NAVIGATETO"))
(unless (find-package "PEOPLE_FINDER::NAVIGATETOREQUEST")
  (make-package "PEOPLE_FINDER::NAVIGATETOREQUEST"))
(unless (find-package "PEOPLE_FINDER::NAVIGATETORESPONSE")
  (make-package "PEOPLE_FINDER::NAVIGATETORESPONSE"))

(in-package "ROS")





(defclass people_finder::NavigateToRequest
  :super ros::object
  :slots (_goal ))

(defmethod people_finder::NavigateToRequest
  (:init
   (&key
    ((:goal __goal) "")
    )
   (send-super :init)
   (setq _goal (string __goal))
   self)
  (:goal
   (&optional __goal)
   (if __goal (setq _goal __goal)) _goal)
  (:serialization-length
   ()
   (+
    ;; string _goal
    4 (length _goal)
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; string _goal
       (write-long (length _goal) s) (princ _goal s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; string _goal
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _goal (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;;
   self)
  )

(defclass people_finder::NavigateToResponse
  :super ros::object
  :slots (_success ))

(defmethod people_finder::NavigateToResponse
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

(defclass people_finder::NavigateTo
  :super ros::object
  :slots ())

(setf (get people_finder::NavigateTo :md5sum-) "3131084dd6e8f576e0dae78f929a00a5")
(setf (get people_finder::NavigateTo :datatype-) "people_finder/NavigateTo")
(setf (get people_finder::NavigateTo :request) people_finder::NavigateToRequest)
(setf (get people_finder::NavigateTo :response) people_finder::NavigateToResponse)

(defmethod people_finder::NavigateToRequest
  (:response () (instance people_finder::NavigateToResponse :init)))

(setf (get people_finder::NavigateToRequest :md5sum-) "3131084dd6e8f576e0dae78f929a00a5")
(setf (get people_finder::NavigateToRequest :datatype-) "people_finder/NavigateToRequest")
(setf (get people_finder::NavigateToRequest :definition-)
      "string goal
---
bool success   # Ritorna true se il goal è stato raggiunto

")

(setf (get people_finder::NavigateToResponse :md5sum-) "3131084dd6e8f576e0dae78f929a00a5")
(setf (get people_finder::NavigateToResponse :datatype-) "people_finder/NavigateToResponse")
(setf (get people_finder::NavigateToResponse :definition-)
      "string goal
---
bool success   # Ritorna true se il goal è stato raggiunto

")



(provide :people_finder/NavigateTo "3131084dd6e8f576e0dae78f929a00a5")


