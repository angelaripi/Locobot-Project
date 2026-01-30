
(cl:in-package :asdf)

(defsystem "app_communication-srv"
  :depends-on (:roslisp-msg-protocol :roslisp-utils )
  :components ((:file "_package")
    (:file "GetUserMessage" :depends-on ("_package_GetUserMessage"))
    (:file "_package_GetUserMessage" :depends-on ("_package"))
  ))