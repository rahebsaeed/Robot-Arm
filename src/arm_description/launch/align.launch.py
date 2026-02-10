import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    pkg_description = get_package_share_directory('arm_description')
    
    # RViz config (reuse the one we fixed)
    rviz_config_path = os.path.join(pkg_description, 'rviz', 'view_arm.rviz')
    
    # Origin Tuner Node
    tuner_node = Node(
        package='arm_description',
        executable='origin_tuner.py',
        name='origin_tuner',
        output='screen'
    )
    
    # RViz
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_path]
    )

    # Robot State Publisher (important for loading the meshes, even if origin is 0 initially)
    xacro_file = os.path.join(pkg_description, 'urdf', 'arm.urdf.xacro')
    from launch.substitutions import Command
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': Command(['xacro ', xacro_file])
        }]
    )

    # Joint State Publisher GUI (Required to connect the links in TF)
    jsp_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui'
    )

    return LaunchDescription([
        robot_state_publisher_node,
        jsp_node,
        tuner_node,
        rviz_node
    ])
