# Four-wheel skid-steer robot — ROS 2 Simulation

A simulation-first engineering project for a four-wheel skid-steer rescue rover. The repository contains a CAD-derived Xacro/URDF robot model, Gazebo Sim worlds and sensors, ROS 2 control configuration, an OpenCV contour-processing node, and a browser dashboard for camera monitoring and rover control.

The goal is not only to run the simulation. This repository is also a learning reference for understanding how robot geometry, physics simulation, ROS 2 nodes, sensor processing, control logic, and a web interface fit together.

<img width="2000" height="820" alt="Rescue Rover project overview" src="https://github.com/user-attachments/assets/02b004de-9d59-4c8a-893a-e3c165237ed5" />

## 🎥 Project Demonstration

Watch the complete project demonstration on YouTube:

[![Rescue Rover — Project Demonstration](https://img.youtube.com/vi/LHzCNXIlVcA/maxresdefault.jpg)](https://youtu.be/LHzCNXIlVcA)

**[▶ Watch the Full Video on YouTube](https://youtu.be/LHzCNXIlVcA)**

This video demonstrates the project in action, showcasing its implementation, simulation environment, and engineering workflow.

## Project status

This is a **simulation and learning project**, not a completed autonomous rescue robot.

| Area | Current implementation | Important boundary |
|---|---|---|
| Robot model | Xacro/URDF with CAD-derived STL visual and collision meshes | Native Fusion 360/STEP assembly files are not included |
| Mechanical structure | Four continuous wheel joints, fixed LiDAR/IMU frames, one camera tilt joint | No pan joint, robotic arm, gripper, or separate encoder hardware |
| Physics | Gazebo Sim worlds, wheel contact, LiDAR, camera, and IMU sensors | Several masses and sensor properties are estimates or provisional values |
| ROS 2 control | Four velocity-commanded wheel joints and one position-commanded camera tilt joint | Diff-drive odometry is configured open-loop, not closed-loop encoder feedback |
| Vision | OpenCV grayscale, blur, Canny edges, contours, bounding boxes, and contour count | Not victim detection, object classification, or a trained AI model |
| Dashboard | Camera streams, status, manual drive, software emergency-stop latch, and reactive LiDAR navigation | HTTP only, no authentication; do not expose to an untrusted network |
| Navigation | Local right-hand-rule behaviour using LiDAR sectors and odometry | No SLAM map, global planner, Nav2, or proof that a complete city route is solved |
| Hardware | CAD references and simulation control interfaces | No STM32 firmware, serial driver, real motor interface, or validated hardware integration |

The camera is currently enabled with **provisional** values: 640 × 480 pixels, 60° horizontal field of view, and 30 Hz. The physical camera model and actual specifications have not been confirmed. The LiDAR zero-angle orientation is also an assumption that must be checked on the real rover.

## System architecture

~~~text
                         GAZEBO SIM
                  city / walled / empty world
                           |
              +------------+-------------+
              |                          |
          LiDAR / IMU                 Camera
              |                          |
              +------ ros_gz_bridge -----+
                           |
                         ROS 2
                           |
       +-------------------+--------------------+
       |                   |                    |
 robot_state_publisher  ros2_control       vision node
       |              controller_manager   OpenCV / cv_bridge
      TF                 |                    |
                         |             /camera/image_processed
                diff_drive_controller   /camera/detection_status
                         |
             /diff_drive_controller/odom
             /diff_drive_controller/cmd_vel
                         |
                  dashboard ROS node
                  /       |       \
             camera    LiDAR     odometry
               |         |          |
               +---------+----------+
                         |
                 HTTP dashboard server
                         |
                Browser at localhost:8000
~~~

The dashboard has two separate responsibilities:
- The **Python ROS 2 node** subscribes to ROS topics, processes LiDAR/odometry for local navigation, and publishes velocity commands.
- The **HTTP server and browser page** display images/status and send user commands to the Python node through HTTP endpoints.

See [System Architecture](docs/architecture.md) for the complete data flow and topic reference.

## Repository layout

~~~text
Rescue_Rover_Simultion-/
├── README.md
├── docs/                                  # Engineering textbook and learning guide
├── archive_inspection/                    # Historical inspection material; not active workspace
└── rescue_rover_ws/
    ├── src/
    │   ├── rescue_rover_description/
    │   │   ├── config/                    # Joints, mass, sensors, controllers, bridges
    │   │   ├── docs/                      # CAD-derived geometry and validation notes
    │   │   ├── launch/                    # Gazebo and RViz launch files
    │   │   ├── meshes/                    # Visual and collision STL files
    │   │   ├── rviz/
    │   │   ├── scripts/                   # Simulation smoke test
    │   │   ├── urdf/                      # Main and included Xacro files
    │   │   └── worlds/                    # city.sdf, walled.sdf, empty.sdf
    │   ├── rescue_rover_vision/
    │   │   ├── launch/
    │   │   └── rescue_rover_vision/contour_processor.py
    │   └── rescue_rover_dashboard/
    │       ├── launch/
    │       ├── templates/index.html
    │       └── rescue_rover_dashboard/
    │           ├── dashboard_node.py
    │           └── dashboard_server.py
    ├── build/                             # Generated colcon output; do not edit
    └── install/                           # Generated colcon output; do not edit
~~~

The source of truth for the robot model is the Xacro and YAML configuration under rescue_rover_description. The checked-in rescue_rover.urdf is an expanded/generated model and should not be edited as the primary source.

## Requirements

The documented target environment is Ubuntu Linux, ROS 2 Jazzy, Gazebo Harmonic / Gazebo Sim 8, colcon, rosdep, and the matching ROS-Gazebo integration packages (including ros_gz_sim, ros_gz_bridge, and gz_ros2_control).

The previous README records a local ROS 2 Humble build/run as well. Package availability differs by distribution. Use one ROS distribution consistently in every terminal and install matching Gazebo/control packages. This documentation update did not independently run the project in ROS 2 or Gazebo.

## Build the workspace

~~~bash
git clone https://github.com/Rifat-Ahmed-569/Rescue_Rover_Simultion-.git
cd Rescue_Rover_Simultion-/rescue_rover_ws
sudo apt update
sudo apt install python3-colcon-common-extensions python3-rosdep
sudo rosdep init   # run once per computer; skip if already initialized
rosdep update
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
~~~

If rosdep reports that it has already been initialized, skip the init command. For every new terminal, source both ROS 2 and the workspace overlay:

~~~bash
source /opt/ros/jazzy/setup.bash
source ~/path/to/Rescue_Rover_Simultion-/rescue_rover_ws/install/setup.bash
~~~

If switching ROS distributions or diagnosing stale generated output, clean and rebuild:

~~~bash
cd ~/path/to/Rescue_Rover_Simultion-/rescue_rover_ws
rm -rf build install log
colcon build --symlink-install
source install/setup.bash
~~~

The repository currently contains generated build/install directories. They are not source code or portable build products. A root .gitignore should prevent new generated output from being added, but already tracked artifacts must be removed from Git separately.

## Run the simulation

Open separate terminals. In **each terminal**, source ROS 2 and the workspace overlay first.

**Terminal 1 — Gazebo city and rover**

~~~bash
ros2 launch rescue_rover_description gazebo.launch.py
~~~

The default world is city.sdf. To use the enclosed maze world:

~~~bash
ros2 launch rescue_rover_description gazebo.launch.py \
  world:="$(ros2 pkg prefix rescue_rover_description)/share/rescue_rover_description/worlds/walled.sdf"
~~~

For an empty physics test world:

~~~bash
ros2 launch rescue_rover_description gazebo.launch.py \
  world:="$(ros2 pkg prefix rescue_rover_description)/share/rescue_rover_description/worlds/empty.sdf"
~~~

**Terminal 2 — OpenCV vision node**

~~~bash
ros2 launch rescue_rover_vision vision.launch.py
~~~

**Terminal 3 — Dashboard**

~~~bash
ros2 launch rescue_rover_dashboard dashboard.launch.py
~~~

Open [http://localhost:8000](http://localhost:8000).

The dashboard provides raw and processed camera streams, detection status, manual controls, a software emergency-stop latch, and a Start Autonomous Solve control. The autonomous routine waits for incoming valid LiDAR data and odometry, then applies local right-hand-rule behaviour. Its requested linear speed is clamped in the node to 0.02–0.12 m/s.

**Optional Terminal 4 — RViz**

While Gazebo is running, open RViz with the saved configuration:

~~~bash
rviz2 -d "$(ros2 pkg prefix rescue_rover_description)/share/rescue_rover_description/rviz/rescue_rover.rviz"
~~~

The Gazebo launch process already publishes the robot TF. Avoid starting a second robot_state_publisher for the same robot.

## Verify the ROS graph

~~~bash
ros2 node list
ros2 topic list
ros2 topic hz /scan
ros2 topic hz /camera/image_raw
ros2 topic hz /camera/image_processed
ros2 topic echo /joint_states --once
ros2 topic echo /diff_drive_controller/odom --once
ros2 control list_controllers
~~~

Expected main topics:

| Topic | Message type | Producer / purpose |
|---|---|---|
| /clock | rosgraph_msgs/msg/Clock | Gazebo simulation clock |
| /scan | sensor_msgs/msg/LaserScan | Gazebo LiDAR through ros_gz_bridge |
| /imu | sensor_msgs/msg/Imu | Gazebo IMU through ros_gz_bridge |
| /camera/image_raw | sensor_msgs/msg/Image | Gazebo camera through ros_gz_bridge |
| /camera/camera_info | sensor_msgs/msg/CameraInfo | Camera calibration metadata |
| /camera/image_processed | sensor_msgs/msg/Image | OpenCV contour processor |
| /camera/detection_status | std_msgs/msg/String | Contour count above the area threshold |
| /joint_states | sensor_msgs/msg/JointState | Joint state broadcaster |
| /diff_drive_controller/odom | nav_msgs/msg/Odometry | Diff-drive controller odometry |
| /diff_drive_controller/cmd_vel | geometry_msgs/msg/TwistStamped | Velocity command input |

A topic appearing in ros2 topic list does not prove messages are arriving. Use ros2 topic hz, ros2 topic echo, and the dashboard connection indicators.

## Important implementation details

### Robot model
- REP-103 convention: X forward, Y left, Z up.
- The root frame is base_footprint; base_link is 32.5 mm above it.
- Four continuous wheel joints rotate about +Y.
- The camera has one revolute tilt joint from -30° to +60°.
- LiDAR and IMU are fixed links.
- Visual meshes are detailed STL exports; collision meshes are simplified convex shapes. Wheel collision uses a cylinder for smoother physics contact.
- CAD-derived link origins, joint origins, masses, centres of mass, and inertia values are documented under rescue_rover_description/docs.

### Control
The ros2_control configuration exposes velocity command interfaces for four wheels and a position command interface for camera tilt. The current diff_drive_controller configuration sets open_loop: true. Odometry is therefore based on commanded motion rather than closed-loop wheel encoder feedback.

### Vision
The contour processor subscribes to /camera/image_raw, converts each image to OpenCV BGR, creates a grayscale and blurred image, runs Canny edge detection, extracts external contours, filters them by area, draws rectangles, and publishes the processed image plus a detected=N status string. A contour is not a semantic object label.

### Autonomous mode
The dashboard navigation code uses LiDAR front/left/right sectors and odometry yaw/position. It prefers a right branch at a junction, continues forward when appropriate, turns left when necessary, and turns around at a dead end. It is a local reactive behaviour, not a map-building or global path-planning system.

## Documentation and learning path

1. [Documentation index and study order](docs/README.md)
2. [System architecture and ROS topic flow](docs/architecture.md)
3. [Source-code walkthrough](docs/source-code-walkthrough.md)
4. [Rebuild the project from fundamentals](docs/rebuild-from-zero.md)
5. [Audit findings, limitations, and validation status](docs/known-limitations.md)

The CAD-derived model notes remain in rescue_rover_description/docs, including links and joints, coordinate frames, mesh inventory, sensor mounting, physical properties, assumptions, and the existing validation report.

## Safety and security

- This is simulation software. Do not connect the autonomous command path to a physical rover without a separate hardware safety review.
- The dashboard binds to 0.0.0.0:8000 and has no authentication or TLS. Use it only on a trusted network. Do not port-forward it or expose it to the public internet.
- The dashboard emergency stop is a software command latch, not a physical safety-rated emergency-stop circuit.
- Manual command limits are not fully enforced by the current server. max_linear and max_angular are declared but are not applied in the command path. Treat manual control as experimental.
- Verify motor polarity, wheel limits, braking, sensor orientation, and physical emergency-stop behaviour before hardware testing.

## License and third-party assets

No project license has been selected yet; ROS package manifests still contain placeholder maintainer and license metadata. Until a license is added and third-party mesh terms are checked, do not assume that every asset may be redistributed or reused.

---

**Primary packages:** rescue_rover_description, rescue_rover_vision, rescue_rover_dashboard  
**Current target:** ROS 2 Jazzy + Gazebo Harmonic
