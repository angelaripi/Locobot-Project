execute_process(COMMAND "/home/locobot/LoCoBot_Thesis/locobot_ws/build/app_communication/catkin_generated/python_distutils_install.sh" RESULT_VARIABLE res)

if(NOT res EQUAL 0)
  message(FATAL_ERROR "execute_process(/home/locobot/LoCoBot_Thesis/locobot_ws/build/app_communication/catkin_generated/python_distutils_install.sh) returned error code ")
endif()
