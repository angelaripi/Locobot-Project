# generated from genmsg/cmake/pkg-genmsg.cmake.em

message(STATUS "people_finder: 0 messages, 1 services")

set(MSG_I_FLAGS "-Isensor_msgs:/opt/ros/noetic/share/sensor_msgs/cmake/../msg;-Igeometry_msgs:/opt/ros/noetic/share/geometry_msgs/cmake/../msg;-Istd_msgs:/opt/ros/noetic/share/std_msgs/cmake/../msg")

# Find all generators
find_package(gencpp REQUIRED)
find_package(geneus REQUIRED)
find_package(genlisp REQUIRED)
find_package(gennodejs REQUIRED)
find_package(genpy REQUIRED)

add_custom_target(people_finder_generate_messages ALL)

# verify that message/service dependencies have not changed since configure



get_filename_component(_filename "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv" NAME_WE)
add_custom_target(_people_finder_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "people_finder" "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv" ""
)

#
#  langs = gencpp;geneus;genlisp;gennodejs;genpy
#

### Section generating for lang: gencpp
### Generating Messages

### Generating Services
_generate_srv_cpp(people_finder
  "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/people_finder
)

### Generating Module File
_generate_module_cpp(people_finder
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/people_finder
  "${ALL_GEN_OUTPUT_FILES_cpp}"
)

add_custom_target(people_finder_generate_messages_cpp
  DEPENDS ${ALL_GEN_OUTPUT_FILES_cpp}
)
add_dependencies(people_finder_generate_messages people_finder_generate_messages_cpp)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv" NAME_WE)
add_dependencies(people_finder_generate_messages_cpp _people_finder_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(people_finder_gencpp)
add_dependencies(people_finder_gencpp people_finder_generate_messages_cpp)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS people_finder_generate_messages_cpp)

### Section generating for lang: geneus
### Generating Messages

### Generating Services
_generate_srv_eus(people_finder
  "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/people_finder
)

### Generating Module File
_generate_module_eus(people_finder
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/people_finder
  "${ALL_GEN_OUTPUT_FILES_eus}"
)

add_custom_target(people_finder_generate_messages_eus
  DEPENDS ${ALL_GEN_OUTPUT_FILES_eus}
)
add_dependencies(people_finder_generate_messages people_finder_generate_messages_eus)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv" NAME_WE)
add_dependencies(people_finder_generate_messages_eus _people_finder_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(people_finder_geneus)
add_dependencies(people_finder_geneus people_finder_generate_messages_eus)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS people_finder_generate_messages_eus)

### Section generating for lang: genlisp
### Generating Messages

### Generating Services
_generate_srv_lisp(people_finder
  "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/people_finder
)

### Generating Module File
_generate_module_lisp(people_finder
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/people_finder
  "${ALL_GEN_OUTPUT_FILES_lisp}"
)

add_custom_target(people_finder_generate_messages_lisp
  DEPENDS ${ALL_GEN_OUTPUT_FILES_lisp}
)
add_dependencies(people_finder_generate_messages people_finder_generate_messages_lisp)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv" NAME_WE)
add_dependencies(people_finder_generate_messages_lisp _people_finder_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(people_finder_genlisp)
add_dependencies(people_finder_genlisp people_finder_generate_messages_lisp)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS people_finder_generate_messages_lisp)

### Section generating for lang: gennodejs
### Generating Messages

### Generating Services
_generate_srv_nodejs(people_finder
  "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/people_finder
)

### Generating Module File
_generate_module_nodejs(people_finder
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/people_finder
  "${ALL_GEN_OUTPUT_FILES_nodejs}"
)

add_custom_target(people_finder_generate_messages_nodejs
  DEPENDS ${ALL_GEN_OUTPUT_FILES_nodejs}
)
add_dependencies(people_finder_generate_messages people_finder_generate_messages_nodejs)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv" NAME_WE)
add_dependencies(people_finder_generate_messages_nodejs _people_finder_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(people_finder_gennodejs)
add_dependencies(people_finder_gennodejs people_finder_generate_messages_nodejs)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS people_finder_generate_messages_nodejs)

### Section generating for lang: genpy
### Generating Messages

### Generating Services
_generate_srv_py(people_finder
  "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/people_finder
)

### Generating Module File
_generate_module_py(people_finder
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/people_finder
  "${ALL_GEN_OUTPUT_FILES_py}"
)

add_custom_target(people_finder_generate_messages_py
  DEPENDS ${ALL_GEN_OUTPUT_FILES_py}
)
add_dependencies(people_finder_generate_messages people_finder_generate_messages_py)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/locobot/LoCoBot_Thesis/locobot_ws/src/people_finder/srv/NavigateTo.srv" NAME_WE)
add_dependencies(people_finder_generate_messages_py _people_finder_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(people_finder_genpy)
add_dependencies(people_finder_genpy people_finder_generate_messages_py)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS people_finder_generate_messages_py)



if(gencpp_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/people_finder)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/people_finder
    DESTINATION ${gencpp_INSTALL_DIR}
  )
endif()
if(TARGET sensor_msgs_generate_messages_cpp)
  add_dependencies(people_finder_generate_messages_cpp sensor_msgs_generate_messages_cpp)
endif()
if(TARGET geometry_msgs_generate_messages_cpp)
  add_dependencies(people_finder_generate_messages_cpp geometry_msgs_generate_messages_cpp)
endif()

if(geneus_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/people_finder)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/people_finder
    DESTINATION ${geneus_INSTALL_DIR}
  )
endif()
if(TARGET sensor_msgs_generate_messages_eus)
  add_dependencies(people_finder_generate_messages_eus sensor_msgs_generate_messages_eus)
endif()
if(TARGET geometry_msgs_generate_messages_eus)
  add_dependencies(people_finder_generate_messages_eus geometry_msgs_generate_messages_eus)
endif()

if(genlisp_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/people_finder)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/people_finder
    DESTINATION ${genlisp_INSTALL_DIR}
  )
endif()
if(TARGET sensor_msgs_generate_messages_lisp)
  add_dependencies(people_finder_generate_messages_lisp sensor_msgs_generate_messages_lisp)
endif()
if(TARGET geometry_msgs_generate_messages_lisp)
  add_dependencies(people_finder_generate_messages_lisp geometry_msgs_generate_messages_lisp)
endif()

if(gennodejs_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/people_finder)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/people_finder
    DESTINATION ${gennodejs_INSTALL_DIR}
  )
endif()
if(TARGET sensor_msgs_generate_messages_nodejs)
  add_dependencies(people_finder_generate_messages_nodejs sensor_msgs_generate_messages_nodejs)
endif()
if(TARGET geometry_msgs_generate_messages_nodejs)
  add_dependencies(people_finder_generate_messages_nodejs geometry_msgs_generate_messages_nodejs)
endif()

if(genpy_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/people_finder)
  install(CODE "execute_process(COMMAND \"/usr/bin/python3\" -m compileall \"${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/people_finder\")")
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/people_finder
    DESTINATION ${genpy_INSTALL_DIR}
  )
endif()
if(TARGET sensor_msgs_generate_messages_py)
  add_dependencies(people_finder_generate_messages_py sensor_msgs_generate_messages_py)
endif()
if(TARGET geometry_msgs_generate_messages_py)
  add_dependencies(people_finder_generate_messages_py geometry_msgs_generate_messages_py)
endif()
