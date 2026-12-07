cmake_minimum_required(VERSION 3.8)
project(rescue_rover_description)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY urdf meshes config launch rviz worlds docs scripts
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
