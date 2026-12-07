from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('input_topic', default_value='/camera/image_raw'),
        DeclareLaunchArgument('output_topic', default_value='/camera/image_processed'),
        DeclareLaunchArgument('status_topic', default_value='/camera/detection_status'),
        DeclareLaunchArgument('canny_low', default_value='50'),
        DeclareLaunchArgument('canny_high', default_value='150'),
        DeclareLaunchArgument('minimum_area', default_value='300'),
        Node(
            package='rescue_rover_vision',
            executable='contour_processor',
            output='screen',
            parameters=[{
                'input_topic': LaunchConfiguration('input_topic'),
                'output_topic': LaunchConfiguration('output_topic'),
                'status_topic': LaunchConfiguration('status_topic'),
                'canny_low': LaunchConfiguration('canny_low'),
                'canny_high': LaunchConfiguration('canny_high'),
                'minimum_area': LaunchConfiguration('minimum_area'),
            }],
        ),
    ])
