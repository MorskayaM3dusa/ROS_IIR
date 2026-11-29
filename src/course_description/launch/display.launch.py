import os
import subprocess
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from ament_index_python.packages import get_package_share_directory


def launch_setup(context, *args, **kwargs):
    # Здесь context действителен, можно безопасно вычислить LaunchConfiguration
    xacro_path = LaunchConfiguration('model').perform(context)

    # Напрямую вызвать xacro, избегая проблемы с разбором пробелов в путях в Command
    robot_description = subprocess.check_output(
        ['xacro', xacro_path], text=True
    )

    return [
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[
                {'robot_description': ParameterValue(robot_description, value_type=str)}
            ],
        ),
    ]


def generate_launch_description():
    default_model = os.path.join(
        get_package_share_directory('course_description'),
        'urdf', 'vehicle.urdf.xacro'
    )

    model_arg = DeclareLaunchArgument(
        'model',
        default_value=default_model,
        description='Путь к xacro файлу модели робота'
    )

    return LaunchDescription([
        model_arg,
        OpaqueFunction(function=launch_setup),
    ])