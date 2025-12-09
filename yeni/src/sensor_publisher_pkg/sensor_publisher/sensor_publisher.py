import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random
import math

class SensorPublisher(Node):
    def __init__(self):
        super().__init__('sensor_publisher')
        self.publisher_ = self.create_publisher(Float32, '/sensor_value', 10)
        self.timer = self.create_timer(0.1, self.publish_sensor_data)
        self.counter = 0

    def publish_sensor_data(self):
        # Varsayılan: rastgele sayı
        data = random.uniform(0, 20)
        # Alternatifler:
        # data = math.sin(self.counter * 0.1)
        # data = float(self.counter)
        self.counter += 1
        msg = Float32()
        msg.data = float(data)
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published: {data}')


def main(args=None):
    rclpy.init(args=args)
    node = SensorPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

