
(cl:in-package :asdf)

(defsystem "people_finder-srv"
  :depends-on (:roslisp-msg-protocol :roslisp-utils )
  :components ((:file "_package")
    (:file "NavigateTo" :depends-on ("_package_NavigateTo"))
    (:file "_package_NavigateTo" :depends-on ("_package"))
  ))