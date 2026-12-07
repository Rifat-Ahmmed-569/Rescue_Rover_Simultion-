"""Launch RViz2 with the rescue rover TF and camera-tilt GUI."""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    share = get_package_share_directory("rescue_rover_description")
    xacro_file = os.path.join(share, "urdf", "rescue_rover.xacro")

    robot_description = ParameterValue(
        Command([
            "xacro ", xacro_file,
            " sim:=false",
            " lidar_yaw:=", LaunchConfiguration("lidar_yaw"),
        ]),
        value_type=str,
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            "lidar_yaw",
            default_value="config",
            description="LiDAR yaw in radians, or 'config' to use joints.yaml",
        ),
        DeclareLaunchArgument(
            "rviz_config",
            default_value=os.path.join(share, "rviz", "rescue_rover.rviz"),
        ),
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            parameters=[{"robot_description": robot_description}],
            output="screen",
        ),
        Node(
            package="joint_state_publisher_gui",
            executable="joint_state_publisher_gui",
            output="screen",
        ),
        Node(
            package="rviz2",
            executable="rviz2",
            arguments=["-d", LaunchConfiguration("rviz_config")],
            output="screen",
        ),
    ])
