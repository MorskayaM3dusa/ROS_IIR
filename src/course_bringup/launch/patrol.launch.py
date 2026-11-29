from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    # Аргументы запуска
    namespace_arg = DeclareLaunchArgument('namespace', default_value='robot_a')
    record_arg = DeclareLaunchArgument('record', default_value='false')
    bag_dir_arg = DeclareLaunchArgument('bag_dir', default_value='bag')
    subscriber_reliability_arg = DeclareLaunchArgument(
        'subscriber_reliability', default_value='best_effort'
    )

    namespace = LaunchConfiguration('namespace')
    record = LaunchConfiguration('record')
    bag_dir = LaunchConfiguration('bag_dir')
    subscriber_reliability = LaunchConfiguration('subscriber_reliability')

    # turtlesim запускается глобально (без пространства имён)
    turtlesim = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='turtlesim',
        output='screen',
    )

    # patrol в пространстве имён, переназначаем cmd_vel -> /turtle1/cmd_vel
    patrol = Node(
        package='patrol',
        executable='patrol',
        name='patrol',
        namespace=namespace,
        output='screen',
        remappings=[('cmd_vel', '/turtle1/cmd_vel')],
    )

    # pose_relay в пространстве имён: читает /turtle1/pose, публикует sensor_pose (best_effort)
    pose_relay = Node(
        package='course_bringup',
        executable='pose_relay',
        name='pose_relay',
        namespace=namespace,
        output='screen',
    )

    # Отдельный подписчик с настраиваемым QoS reliability
    qos_subscriber = Node(
        package='course_bringup',
        executable='qos_subscriber',
        name='qos_subscriber',
        namespace=namespace,
        output='screen',
        parameters=[{'reliability': subscriber_reliability}],
    )

    # Запись в MCAP через ros2 bag record (только если record:=true)
    bag_record = ExecuteProcess(
        condition=IfCondition(record),
        cmd=[
            'ros2', 'bag', 'record', '-s', 'mcap', '-o', bag_dir,
            '--topics',
            PythonExpression(["'", namespace, "/sensor_pose'"]),
        ],
        output='screen',
    )

    return LaunchDescription([
        namespace_arg,
        record_arg,
        bag_dir_arg,
        subscriber_reliability_arg,
        turtlesim,
        patrol,
        pose_relay,
        qos_subscriber,
        bag_record,
    ])
