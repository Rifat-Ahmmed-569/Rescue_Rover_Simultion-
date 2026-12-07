



**ROS 2-Based Mobile Robot Simulation**
---
![Visual meshes and collision shapes] <img width="2000" height="820" alt="image" src="https://github.com/user-attachments/assets/e3b15fb3-e017-46b8-b904-462833c6bf48" />
---

---
## 🎥 Project Demonstration

Watch the complete project demonstration on YouTube:

[![Rescue Rover — Project Demonstration](https://img.youtube.com/vi/LHzCNXIlVcA/maxresdefault.jpg)](https://youtu.be/LHzCNXIlVcA)

**[▶ Watch the Full Video on YouTube](https://youtu.be/LHzCNXIlVcA)**

This video demonstrates the project in action, showcasing its implementation, simulation environment, and engineering workflow.
This video demonstrates the project in action, showcasing its implementation, simulation environment, and engineering workflow.
---
This project focuses on developing and simulating a four-wheel skid-steer mobile robot using ROS 2 and Gazebo.

The robot is designed with a modular software architecture that connects robot modeling, simulation, sensor integration, perception, control, and a web-based monitoring interface.

**Key Features:**

- **Robot Modeling:** URDF/Xacro-based robot description with 3D mesh integration, wheel joints, camera, LiDAR, and IMU frames.
- **Gazebo Simulation:** Simulated robot environment with sensor integration and differential-drive control.
- **RViz2 Visualization:** Robot model, sensor frames, and ROS 2 data visualization.
- **LiDAR Integration:** Laser scan data processing for detecting nearby obstacles.
- **Camera and OpenCV:** Image processing using grayscale conversion, Gaussian blur, Canny edge detection, and contour detection.
- **Web Dashboard:** Custom browser-based interface for monitoring robot data and controlling movement.
- **Manual Control:** Velocity commands through the dashboard, including a software emergency-stop mechanism and dead-man timeout.
- **Reactive Navigation:** Basic obstacle-aware movement using LiDAR data and a right-hand-rule approach.

The project is structured to make each subsystem understandable and independently developable. The next stages include improving the control architecture, implementing SLAM and Nav2, and eventually integrating the software with physical hardware.

**Source Code and Documentation:**  
https://github.com/Rifat-Ahmed-569/Rescue_Rover_Simultion-

#Robotics #ROS2 #Gazebo #RViz2 #OpenCV #RobotSimulation #AutonomousRobotics
