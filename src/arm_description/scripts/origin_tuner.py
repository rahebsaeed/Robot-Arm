#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
import tf2_ros
import math

def euler_to_quaternion(roll, pitch, yaw):
    cy = math.cos(yaw * 0.5)
    sy = math.sin(yaw * 0.5)
    cp = math.cos(pitch * 0.5)
    sp = math.sin(pitch * 0.5)
    cr = math.cos(roll * 0.5)
    sr = math.sin(roll * 0.5)

    qw = cr * cp * cy + sr * sp * sy
    qx = sr * cp * cy - cr * sp * sy
    qy = cr * sp * cy + sr * cp * sy
    qz = cr * cp * sy - sr * sp * cy
    return qx, qy, qz, qw

class OriginTuner(Node):
    def __init__(self):
        super().__init__('origin_tuner')
        self.tf_broadcaster = tf2_ros.TransformBroadcaster(self)
        
        # Link pairings to tune
        self.joints = ['joint_1', 'joint_2', 'joint_3']
        self.parents = ['base_link', 'shoulder_link', 'arm_1_link']
        self.children = ['shoulder_link', 'arm_1_link', 'arm_2_link']
        
        # Declare parameters for each joint
        for joint in self.joints:
            self.declare_parameter(f'{joint}.x', 0.0)
            self.declare_parameter(f'{joint}.y', 0.0)
            self.declare_parameter(f'{joint}.z', 0.0)
            self.declare_parameter(f'{joint}.roll', 0.0)
            self.declare_parameter(f'{joint}.pitch', 0.0)
            self.declare_parameter(f'{joint}.yaw', 0.0)

        self.timer = self.create_timer(0.1, self.broadcast_transforms)
        self.get_logger().info("Origin Tuner Started!")
        self.get_logger().info("Use: 'ros2 param set /origin_tuner joint_1.z 0.05' to move pieces live in RViz.")

    def broadcast_transforms(self):
        for i in range(len(self.joints)):
            name = self.joints[i]
            parent = self.parents[i]
            child = self.children[i]
            
            x = self.get_parameter(f'{name}.x').value
            y = self.get_parameter(f'{name}.y').value
            z = self.get_parameter(f'{name}.z').value
            roll = self.get_parameter(f'{name}.roll').value
            pitch = self.get_parameter(f'{name}.pitch').value
            yaw = self.get_parameter(f'{name}.yaw').value

            t = TransformStamped()
            t.header.stamp = self.get_clock().now().to_msg()
            t.header.frame_id = parent
            t.child_frame_id = child + "_tuned" # Use a suffix to avoid conflict with URDF if running together
            
            t.transform.translation.x = x
            t.transform.translation.y = y
            t.transform.translation.z = z
            
            qx, qy, qz, qw = euler_to_quaternion(roll, pitch, yaw)
            t.transform.rotation.x = qx
            t.transform.rotation.y = qy
            t.transform.rotation.z = qz
            t.transform.rotation.w = qw

            self.tf_broadcaster.sendTransform(t)

def main():
    rclpy.init()
    node = OriginTuner()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
