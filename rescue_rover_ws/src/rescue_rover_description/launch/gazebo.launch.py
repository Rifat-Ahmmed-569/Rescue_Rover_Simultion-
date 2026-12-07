"""Spawn the rescue rover in Fortress with ros2_control."""

import os

from ament_index_python.packages import get_package_prefix, get_package_share_directory
from launch import LaunchDescription
from launch.actions import AppendEnvironmentVariable, DeclareLaunchArgument, IncludeLaunchDescription, RegisterEventHandler, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch.event_handlers import OnProcessExit


def generate_launch_description():
    share = get_package_share_directory("rescue_rover_description")
    xacro_file = os.path.join(share, "urdf", "rescue_rover.xacro")

    robot_description = ParameterValue(
        Command([
            "xacro ", xacro_file,
            " sim:=true",
            " lidar_yaw:=config",
            " camera_hfov:=", LaunchConfiguration("camera_hfov"),
            " camera_width:=", LaunchConfiguration("camera_width"),
            " camera_height:=", LaunchConfiguration("camera_height"),
            " camera_rate:=", LaunchConfiguration("camera_rate"),
        ]),
        value_type=str,
    )

    world_file = LaunchConfiguration("world")
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(get_package_share_directory("ros_gz_sim"), "launch", "gz_sim.launch.py")
        ),
        launch_arguments={"gz_args": ["-r -v 2 ", world_file]}.items(),
    )

    state_publisher = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[{"robot_description": robot_description, "use_sim_time": True}],
        output="screen",
    )

    spawn = Node(
        package="ros_gz_sim",
        executable="create",
        arguments=["-topic", "robot_description", "-name", "rescue_rover", "-x", "0", "-y", "0", "-z", "0.05"],
        output="screen",
    )

    def controller_spawner(name):
        return Node(package="controller_manager", executable="spawner", arguments=[name, "--controller-manager", "/controller_manager"], output="screen")

    joint_states = controller_spawner("joint_state_broadcaster")
    diff_drive = controller_spawner("diff_drive_controller")
    camera_tilt = controller_spawner("camera_tilt_controller")

    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        parameters=[{"config_file": os.path.join(share, "config", "gz_bridge.yaml")}],
        output="screen",
    )

    return LaunchDescription([
        DeclareLaunchArgument("world", default_value=os.path.join(share, "worlds", "city.sdf")),
        DeclareLaunchArgument("camera_hfov", default_value="1.0471975511965976", description="Provisional camera horizontal FOV in radians"),
        DeclareLaunchArgument("camera_width", default_value="640", description="Provisional camera image width in pixels"),
        DeclareLaunchArgument("camera_height", default_value="480", description="Provisional camera image height in pixels"),
        DeclareLaunchArgument("camera_rate", default_value="30.0", description="Provisional camera update rate in Hz"),
        AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", os.path.join(get_package_prefix("rescue_rover_description"), "share")),
        gazebo,
        state_publisher,
        bridge,
        TimerAction(period=3.0, actions=[spawn]),
        RegisterEventHandler(OnProcessExit(target_action=spawn, on_exit=[joint_states])),
        RegisterEventHandler(OnProcessExit(target_action=joint_states, on_exit=[diff_drive, camera_tilt])),
    ])
