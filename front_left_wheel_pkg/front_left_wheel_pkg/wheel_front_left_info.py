#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int32


class WheelFrontLeftInfoNode(Node): 
    def __init__(self):
        super().__init__("wheel_front_left_info")
        self.subscriber_ = self.create_subscription(
            Int32, "wheel_front_left_speed", self.callback_wheel_front_left_speed, 10)
        self.angle_subscriber_ = self.create_subscription(
            Int32, "wheel_front_left_angle", self.callback_wheel_front_left_angle, 10)
        self.get_logger().info("data subscription has been started.")

    def callback_wheel_front_left_speed(self, speed_msg: Int32):
        self.get_logger().info(f"speed is now {speed_msg.data}")

    def callback_wheel_front_left_angle(self, angle_msg: Int32):
        self.get_logger().info(f"angle is now {angle_msg.data}")


def main(args=None):
    rclpy.init(args=args)
    node = WheelFrontLeftInfoNode() 
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()