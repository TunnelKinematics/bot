from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch_ros.actions import Node

CONFIG = get_package_share_path('bot_bringup') / 'config' / 'oak.yaml'


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='depthai_ros_driver', executable='camera_node', name='oak', output='screen',
            parameters=[str(CONFIG)]),
    ])
