from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('port', default_value='8000'),
        DeclareLaunchArgument('raw_topic', default_value='/camera/image_raw'),
        DeclareLaunchArgument('processed_topic', default_value='/camera/image_processed'),
        DeclareLaunchArgument('status_topic', default_value='/camera/detection_status'),
        DeclareLaunchArgument('scan_topic', default_value='/scan'),
        DeclareLaunchArgument('odom_topic', default_value='/diff_drive_controller/odom'),
        DeclareLaunchArgument('lidar_yaw', default_value='3.141592653589793'),
        DeclareLaunchArgument('autonomous_speed', default_value='0.12'),
        DeclareLaunchArgument('command_topic', default_value='/diff_drive_controller/cmd_vel'),
        DeclareLaunchArgument('max_linear', default_value='0.5'),
        DeclareLaunchArgument('max_angular', default_value='1.0'),
        Node(
            package='rescue_rover_dashboard',
            executable='dashboard_node',
            output='screen',
            parameters=[{
                'port': LaunchConfiguration('port'),
                'raw_topic': LaunchConfiguration('raw_topic'),
                'processed_topic': LaunchConfiguration('processed_topic'),
                'status_topic': LaunchConfiguration('status_topic'),
                'scan_topic': LaunchConfiguration('scan_topic'),
                'odom_topic': LaunchConfiguration('odom_topic'),
                'lidar_yaw': LaunchConfiguration('lidar_yaw'),
                'autonomous_speed': LaunchConfiguration('autonomous_speed'),
                'command_topic': LaunchConfiguration('command_topic'),
                'max_linear': LaunchConfiguration('max_linear'),
                'max_angular': LaunchConfiguration('max_angular'),
            }],
        ),
    ])
