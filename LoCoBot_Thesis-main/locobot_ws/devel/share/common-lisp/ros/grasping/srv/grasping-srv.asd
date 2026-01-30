
(cl:in-package :asdf)

(defsystem "grasping-srv"
  :depends-on (:roslisp-msg-protocol :roslisp-utils )
  :components ((:file "_package")
    (:file "FindAndGraspObject" :depends-on ("_package_FindAndGraspObject"))
    (:file "_package_FindAndGraspObject" :depends-on ("_package"))
  ))