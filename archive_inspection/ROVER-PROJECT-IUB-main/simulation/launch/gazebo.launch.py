"""Spawn the rescue rover in Gazebo Sim (Harmonic) with ros2_control, sensors and the ROS bridge.

  ros2 launch rescue_rover_description gazebo.launch.py                 # empty world
  ros2 launch rescue_rover_description gazebo.launch.py world:=walled   # 4 x 4 m walled test world

The camera sensor exists only when its field of view and resolution are given, in config/sensors.yaml or here:
  ros2 launch rescue_rover_description gazebo.launch.py camera_hfov:=<rad> camera_width:=<px> camera_height:=<px>
"""
import os

from ament_index_python.packages import get_package_prefix, get_package_share_directory
from launch import LaunchDescription
from launch.actions import (AppendEnvironmentVariable, DeclareLaunchArgument, IncludeLaunchDescription,
                            RegisterEventHandler)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution, PythonExpression
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

PASS_THROUGH = ["lidar_yaw", "wheel_mu1", "wheel_mu2", "camera_hfov", "camera_width", "camera_height"]


def generate_launch_description():
    share = get_package_share_directory("rescue_rover_description")
    xacro_file = os.path.join(share, "urdf", "rescue_rover.xacro")
    controllers_file = os.path.join(share, "config", "controllers.yaml")
    bridge_file = os.path.join(share, "config", "gz_bridge.yaml")

    world = LaunchConfiguration("world")
    world_file = PathJoinSubstitution([share, "worlds", PythonExpression(["'", world, "' + '.sdf'"])])

    command = ["xacro ", xacro_file, " sim:=true", " controllers_file:=", controllers_file]
    for name in PASS_THROUGH:
        command += [" ", name, ":=", LaunchConfiguration(name)]
    robot_description = ParameterValue(Command(command), value_type=str)

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory("ros_gz_sim"), "launch", "gz_sim.launch.py")),
        launch_arguments={"gz_args": ["-r -v 2 ", world_file]}.items(),
    )

    state_publisher = Node(
        package="robot_state_publisher", executable="robot_state_publisher", output="screen",
        parameters=[{"robot_description": robot_description, "use_sim_time": True}],
    )

    spawn = Node(
        package="ros_gz_sim", executable="create", output="screen",
        arguments=["-topic", "robot_description", "-name", "rescue_rover", "-x", "0", "-y", "0", "-z", "0.02"],
    )

    bridge = Node(
        package="ros_gz_bridge", executable="parameter_bridge", output="screen",
        parameters=[{"config_file": bridge_file, "use_sim_time": True}],
    )

    def spawner(name):
        return Node(package="controller_manager", executable="spawner", output="screen",
                    arguments=[name, "--controller-manager", "/controller_manager"])

    joint_states = spawner("joint_state_broadcaster")
    diff_drive = spawner("diff_drive_controller")
    camera_tilt = spawner("camera_tilt_controller")

    return LaunchDescription([
        DeclareLaunchArgument("world", default_value="empty", description="empty | walled"),
        DeclareLaunchArgument("lidar_yaw", default_value="config",
                              description="yaw of lidar_link in rad, or 'config' to use config/joints.yaml"),
        DeclareLaunchArgument("wheel_mu1", default_value="1.0", description="tyre friction, first direction"),
        DeclareLaunchArgument("wheel_mu2", default_value="1.0", description="tyre friction, second direction"),
        DeclareLaunchArgument("camera_hfov", default_value="config", description="rad, or 'config'"),
        DeclareLaunchArgument("camera_width", default_value="config", description="px, or 'config'"),
        DeclareLaunchArgument("camera_height", default_value="config", description="px, or 'config'"),
        # meshes are referenced as package://rescue_rover_description/...; Gazebo resolves them through this path
        AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH",
                                  os.path.join(get_package_prefix("rescue_rover_description"), "share")),
        gazebo,
        state_publisher,
        spawn,
        bridge,
        RegisterEventHandler(OnProcessExit(target_action=spawn, on_exit=[joint_states])),
        RegisterEventHandler(OnProcessExit(target_action=joint_states, on_exit=[diff_drive, camera_tilt])),
    ])
