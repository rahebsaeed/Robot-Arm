# 🤖 ROS 2 Robot Arm Project (CAD to RViz)

This repository contains the configuration and description for a 3-DOF Robot Arm, automated using the `onshape-to-robot` tool.

## 🚀 Overview
The project automates the creation of a URDF (Unified Robot Description Format) file directly from an Onshape CAD assembly, ensuring that the kinematic chain and geometry are perfectly synced.

![CAD Assembly](img/CAD.png)

## 📁 Project Structure
- `src/arm_description`: ROS 2 package containing URDFs, meshes, and launch files.
- `src/onshape_robot`: Configuration and workspace for the `onshape-to-robot` tool.
- `urdf/robot_auto.urdf`: The final automated robot model.

## 🛠️ Prerequisites
- **Ubuntu 20.04 (Foxy)**
- **ROS 2 Foxy Fitzroy**
- **onshape-to-robot** tools:
  ```bash
  pip install onshape-to-robot
  sudo apt install openscad meshlab
  ```

## ⚙️ How to Generate the URDF
1. **Configure API Keys**:
   Set your Onshape credentials as environment variables:
   ```bash
   export ONSHAPE_API=https://cad.onshape.com
   export ONSHAPE_ACCESS_KEY=YOUR_ACCESS_KEY
   export ONSHAPE_SECRET_KEY=YOUR_SECRET_KEY
   ```
2. **Run Conversion**:
   ```bash
   cd src/onshape_robot
   onshape-to-robot .
   ```
3. **Post-Process**:
   The tool generates meshes and a raw URDF. The project includes a post-processing step to add a `world` link and fix mesh paths.

## 📺 Visualization (RViz)
To see the robot and control its 3 joints via sliders:

1. **Build the Workspace**:
   ```bash
   colcon build --packages-select arm_description
   ```
2. **Source and Launch**:
   ```bash
   source install/setup.bash
   ros2 launch arm_description display.launch.py model:=src/arm_description/urdf/robot_auto.urdf
   ```

![RViz Visualization](img/Rviz.png)

## 🌍 Physics Simulation (Gazebo)
To simulate the robot with gravity and physics:

1. **Build the packages**:
   ```bash
   colcon build --packages-select arm_description arm_gazebo
   ```
2. **Launch Simulation**:
   ```bash
   source install/setup.bash
   ros2 launch arm_gazebo gazebo.launch.py
   ```

![Gazebo Simulation](img/Gazebo.png)

## 🕹️ Coordinated Motion Control
To move the robot automatically using a Python script:

1. **Open a new terminal**.
2. **Source and Run**:
   ```bash
   source /opt/ros/foxy/setup.bash
   source install/setup.bash
   ./src/arm_gazebo/scripts/arm_mover.py
   ```
   > [!NOTE]
   > The script will perform a home-to-target-to-home sequence. The script remains active to keep the ROS node alive; press **Ctrl + C** to terminate the script once the movement is done.

### 🎥 Demo Video
![RViz & Gazebo Demo](video/Rviz&Gazebo.mp4)

## ⛓️ Kinematic Chain
The robot consists of:
- **Base** (`part_11`)
- **Shoulder** (`part_12`) - `joint1` (0 to 180 deg)
- **Arm 1** (`part_13`) - `joint2` (-118 to 60 deg)
- **Arm 2** (`part_14`) - `joint3` (-159 to 19 deg)

---
*Created by Raheb - Advanced Robotics Project 2026*
