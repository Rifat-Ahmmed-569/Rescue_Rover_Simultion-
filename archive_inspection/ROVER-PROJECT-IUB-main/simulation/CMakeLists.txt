cmake_minimum_required(VERSION 3.8)
project(rescue_rover_description)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY urdf meshes config launch worlds rviz
  DESTINATION share/${PROJECT_NAME}
)

install(
  PROGRAMS scripts/sim_smoke_test.py
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
