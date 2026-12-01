#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int32
import sys
import select
import termios
import tty


class WheelFrontLeftNode(Node):
    def __init__(self):
        super().__init__("wheel_front_left") 
        self.speed_ = 0
        self.angle_ = 0
        self.publisher_ = self.create_publisher(Int32, "wheel_front_left_speed", 10)
        self.angle_publisher_ = self.create_publisher(Int32, "wheel_front_left_angle", 10)
        self.timer_ = self.create_timer(0.5, self.publish_data)
        self.get_logger().info("wheel front left speed and angle data publishing has been started.")

    def publish_data(self):
        speed_msg = Int32()
        speed_msg.data = self.speed_
        self.publisher_.publish(speed_msg)

        angle_msg = Int32()
        angle_msg.data = self.angle_
        self.angle_publisher_.publish(angle_msg)

        self.get_logger().info(f"wheel front left speed is currently {speed_msg.data} and angle is {angle_msg.data}")

    def change_speed(self, amount):
        self.speed_ = max(-32, min(64, self.speed_ + amount))

    def change_angle(self, amount):
        self.angle_ = max(-90, min(90, self.angle_ + amount))


def main(args=None):
    rclpy.init(args=args)
    node = WheelFrontLeftNode()

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        while rclpy.ok():
            # Let ROS 2 process your 0.5s timer without blocking the loop
            rclpy.spin_once(node, timeout_sec=0.05)

            if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
                key = sys.stdin.read(1).lower()
                if key == "w":
                    node.change_speed(4)
                elif key == "s":
                    node.change_speed(-4)
                elif key == "a":
                    node.change_angle(5)
                elif key == "d":
                    node.change_angle(-5)
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()