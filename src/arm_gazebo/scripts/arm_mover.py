#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration

class ArmMover(Node):
    def __init__(self):
        super().__init__('arm_mover')
        self.publisher_ = self.create_publisher(JointTrajectory, '/arm_controller/joint_trajectory', 10)
        self.timer = self.create_timer(1.0, self.move_robot)
        self.get_logger().info('Arm Mover Node has been started')
        self.iteration = 0

    def move_robot(self):
        # We only want to send the command once or periodically for demo
        if self.iteration > 0:
            return
        
        self.get_logger().info('Sending coordinated trajectory...')
        
        msg = JointTrajectory()
        msg.joint_names = ['joint1', 'joint2', 'joint3']

        # Point 1: Initial position (Home)
        point1 = JointTrajectoryPoint()
        point1.positions = [0.0, 0.0, 0.0]
        point1.time_from_start = Duration(sec=2, nanosec=0)

        # Point 2: Coordinated movement (The "2 trajectories" at once)
        point2 = JointTrajectoryPoint()
        point2.positions = [1.5, -1.0, 1.0] # Move all 3 joints at once
        point2.time_from_start = Duration(sec=5, nanosec=0)

        # Point 3: Return to home
        point3 = JointTrajectoryPoint()
        point3.positions = [0.0, 0.0, 0.0]
        point3.time_from_start = Duration(sec=8, nanosec=0)

        msg.points = [point1, point2, point3]
        
        self.publisher_.publish(msg)
        self.get_logger().info('Trajectory published!')
        self.iteration += 1

def main(args=None):
    rclpy.init(args=args)
    arm_mover = ArmMover()
    rclpy.spin(arm_mover)
    arm_mover.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
