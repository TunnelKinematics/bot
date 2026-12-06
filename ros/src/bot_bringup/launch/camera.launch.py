from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import GroupAction, IncludeLaunchDescription
from launch_ros.actions import SetRemap

CONFIG = get_package_share_path('bot_bringup') / 'config' / 'oak.yaml'
DRIVER = get_package_share_path('depthai_ros_driver') / 'launch' / 'camera.launch.py'
ARGS = {'name': 'oak', 'camera_model': 'OAK-1', 'parent_frame': 'oak_link', 'params_file': str(CONFIG)}


def generate_launch_description():
    return LaunchDescription([
        GroupAction([
            SetRemap('/robot_description', '/oak/robot_description'),
            IncludeLaunchDescription(str(DRIVER), launch_arguments=ARGS.items()),
        ]),
    ])
