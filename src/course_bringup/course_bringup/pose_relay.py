import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy, DurabilityPolicy
from turtlesim.msg import Pose


def main(args=None):
    rclpy.init(args=args)
    node = Node('pose_relay')

    # Best effort профиль для публикации sensor_pose
    qos_best_effort = QoSProfile(
        reliability=ReliabilityPolicy.BEST_EFFORT,
        history=HistoryPolicy.KEEP_LAST,
        depth=10,
        durability=DurabilityPolicy.VOLATILE,
    )

    last_pose = [None]

    def pose_callback(msg):
        last_pose[0] = msg

    # Подписка на глобальный топик /turtle1/pose (без пространства имён)
    node.create_subscription(Pose, '/turtle1/pose', pose_callback, 10)

    # Публикация sensor_pose в относительном топике (станет /robot_a/sensor_pose с namespace)
    pub = node.create_publisher(Pose, 'sensor_pose', qos_best_effort)

    def timer_callback():
        if last_pose[0] is not None:
            pub.publish(last_pose[0])

    node.create_timer(0.1, timer_callback)

    node.get_logger().info('pose_relay запущен: /turtle1/pose -> sensor_pose (best_effort)')

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
