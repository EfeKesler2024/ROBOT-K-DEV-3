import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class DataProcessor(Node):
    def __init__(self):
        super().__init__('data_processor')
        self.subscription = self.create_subscription(
            Float32,
            '/sensor_value',
            self.listener_callback,
            10)
        self.publisher_ = self.create_publisher(Float32, '/processed_value', 10)
        self.window = []
        self.window_size = 5

    def listener_callback(self, msg):
        data = msg.data
        # Basit hareketli ortalama filtresi
        self.window.append(data)
        if len(self.window) > self.window_size:
            self.window.pop(0)
        processed = sum(self.window) / len(self.window)
        self.publisher_.publish(Float32(data=processed))
        self.get_logger().info(f'Processed: {processed}')


def main(args=None):
    rclpy.init(args=args)
    node = DataProcessor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

