from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='bot_bringup', executable='thermal_camera.py', name='thermal', output='screen'),
    ])
