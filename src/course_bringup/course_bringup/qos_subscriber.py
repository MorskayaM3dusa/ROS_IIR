import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, HistoryPolicy, DurabilityPolicy
from turtlesim.msg import Pose


def main(args=None):
    rclpy.init(args=args)
    node = Node('qos_subscriber')

    reliability_str = node.declare_parameter('reliability', 'best_effort').value

    reliability = (
        ReliabilityPolicy.RELIABLE
        if reliability_str == 'reliable'
        else ReliabilityPolicy.BEST_EFFORT
    )

    qos = QoSProfile(
        reliability=reliability,
        history=HistoryPolicy.KEEP_LAST,
        depth=10,
        durability=DurabilityPolicy.VOLATILE,
    )

    received = [0]

    def callback(msg):
        received[0] += 1
        node.get_logger().info(f'Получено сообщение #{received[0]}')

    node.create_subscription(Pose, 'sensor_pose', callback, qos)

    node.get_logger().info(f'qos_subscriber запущен: reliability={reliability_str}')

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
