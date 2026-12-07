# System Architecture and Data Flow

## 1. Layers

1. **Robot description:** Xacro/URDF defines links, joints, frames, visual/collision geometry, and inertial properties.
2. **Simulation:** Gazebo Sim loads the world, robot, physics, and simulated sensors.
3. **ROS integration:** ros_gz_bridge transports sensor data; robot_state_publisher publishes TF; gz_ros2_control exposes simulated joints to controller_manager.
4. **Application nodes:** the vision node processes camera frames; the dashboard node consumes sensor data, publishes velocity commands, and runs local reactive navigation.
5. **Browser:** an HTTP server exposes camera streams, status, and command endpoints to the HTML/JavaScript interface.

## 2. Data flow

```text
Gazebo world
  ├── LiDAR ──┐
  ├── Camera ─┼── ros_gz_bridge ── ROS 2 topics
  └── IMU ────┘                       │
                                     ├── /scan ─────────────┐
                                     ├── /imu               │
                                     └── /camera/image_raw  │
                                               │            │
                                        contour_processor  │
                                               │            │
                         /camera/image_processed            │
                         /camera/detection_status           │
                                               │            │
                                        dashboard ROS node ─┘
                                               │
                           /diff_drive_controller/cmd_vel
                                               │
                                     diff_drive_controller
                                               │
                                      ros2_control / Gazebo
                                               │
                                         wheel joints

dashboard ROS node ⇄ FrameStore ⇄ HTTP server ⇄ Browser
                   camera JPEGs / status / control requests
```

The dashboard has two responsibilities. Its ROS node handles subscriptions, navigation, watchdogs, and velocity publishing. Its HTTP server serves the webpage and transports image/status/control data.

## 3. Robot frame tree

```text
base_footprint
└── base_link                         fixed
    ├── front_left_wheel_link         continuous
    ├── front_right_wheel_link        continuous
    ├── rear_left_wheel_link          continuous
    ├── rear_right_wheel_link         continuous
    ├── lidar_link                    fixed
    ├── camera_tilt_link              revolute
    │   └── camera_link               fixed
    │       └── camera_optical_frame  fixed
    └── imu_link                      fixed
```

REP-103: X forward, Y left, Z up. Units are metres, radians, and kilograms. The chassis link is 0.0325 m above base_footprint. Wheel centres are x = ±0.07 m, y = ±0.096 m; wheel radius is 0.0325 m and width is 0.022 m. The camera tilt axis is +Y with limits -0.5236 to +1.0472 rad. The LiDAR frame yaw of pi is an assumption that needs hardware verification.

## 4. Main ROS topics

| Topic | Message type | Direction / purpose |
|---|---|---|
| `/clock` | `rosgraph_msgs/msg/Clock` | Gazebo simulation time |
| `/scan` | `sensor_msgs/msg/LaserScan` | Gazebo LiDAR through bridge |
| `/imu` | `sensor_msgs/msg/Imu` | Gazebo IMU through bridge |
| `/camera/image_raw` | `sensor_msgs/msg/Image` | Gazebo camera through bridge |
| `/camera/camera_info` | `sensor_msgs/msg/CameraInfo` | Camera calibration metadata |
| `/camera/image_processed` | `sensor_msgs/msg/Image` | Vision node output |
| `/camera/detection_status` | `std_msgs/msg/String` | Contour count, e.g. detected=3 |
| `/joint_states` | `sensor_msgs/msg/JointState` | Joint state broadcaster |
| `/diff_drive_controller/odom` | `nav_msgs/msg/Odometry` | Diff-drive odometry |
| `/diff_drive_controller/cmd_vel` | `geometry_msgs/msg/TwistStamped` | Dashboard velocity command |
| `/camera_tilt_controller/commands` | `std_msgs/msg/Float64MultiArray` | Tilt command used by smoke test |

## 5. Controller path

Browser → POST `/control` → HTTP handler → thread-safe FrameStore → DashboardNode watchdog timer (20 Hz) → TwistStamped → diff_drive_controller → ros2_control → Gazebo wheel joints.

The browser refreshes held commands every 100 ms. The ROS node stops stale manual commands after 0.25 s. The current controller config has `open_loop: true`; odometry is based on commanded motion, not encoder feedback.

## 6. Vision path

Gazebo camera → `/camera/image_raw` → CvBridge conversion → grayscale → Gaussian blur → Canny → external contours → area threshold → bounding rectangles → `/camera/image_processed` and `/camera/detection_status`.

The node detects image contours, not semantic objects. A contour is not a person/victim classification.

## 7. Dashboard HTTP routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | HTML page |
| GET | `/status` | JSON connection, detection, command, and navigation status |
| GET | `/stream/raw` | Raw MJPEG stream |
| GET | `/stream/processed` | Processed MJPEG stream |
| POST | `/control` | Manual velocity / emergency stop / reset |
| POST | `/autonomous` | Start or stop local reactive navigation |

The server binds to `0.0.0.0:8000` by default. It has no authentication or TLS; use only on a trusted network.

## 8. Reactive navigation

The dashboard node divides LaserScan measurements into front, left, and right sectors, applies a LiDAR yaw offset, and combines those values with odometry position/yaw. It waits for three valid scans (at least 12 valid returns each) and odometry before moving. At junctions it prefers a right branch, otherwise it may continue forward or turn left. It turns away from close front obstacles and uses a watchdog to stop if no scan arrives for more than 0.5 s.

This is a local rule-based behaviour, not SLAM or global path planning. It does not build a persistent map or prove that all city streets have been explored.

## 9. Not implemented

No STM32 firmware, UART/CAN/USB/micro-ROS bridge, real motor-driver interface, separate wheel encoder hardware, trained vision model, SLAM Toolbox, or Nav2 configuration is present. The legacy `rescue_rover_native_control.xacro` uses Ignition Fortress plugin names and is not included by the active top-level Xacro; the active simulation path uses gz_ros2_control.
