cmake_minimum_required(VERSION 3.8)
project(ros2_urdf_xacro_homework)

find_package(ament_cmake REQUIRED)

install(DIRECTORY urdf launch rviz
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
