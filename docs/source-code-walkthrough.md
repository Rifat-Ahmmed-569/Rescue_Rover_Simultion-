# Source-Code Walkthrough

Read each file beside this guide. The purpose is to understand the actual execution path, not to memorise generated code.

## 1. Xacro and URDF

### `rescue_rover.xacro`
This is the top-level robot description. Its major blocks are:

1. XML root and Xacro namespace.
2. Arguments for simulation mode, configuration directory, wheel dimensions, track, and LiDAR yaw.
3. YAML loading with `xacro.load_yaml()`.
4. Conditional values: the string `config` means use the YAML value; a numeric argument overrides it.
5. Include of the generated geometry macros.
6. Helper macros such as `origin_of`, `inertial_of`, `fixed_joint`, and `wheel`.
7. Chassis, four wheels, LiDAR, camera tilt, camera optical frame, and IMU links.
8. Simulation-specific includes only when `sim:=true`.

XML is the markup syntax. URDF is a robot-description format written in XML. Xacro adds macros, properties, arguments, and conditional expansion to generate URDF. YAML stores configuration values; it does not define the kinematic tree.

A link represents a rigid body or coordinate frame. A joint connects a parent link to a child link and defines their allowed relative motion. Fixed joints do not move; continuous joints rotate without finite angular bounds; revolute joints rotate within lower/upper limits.

### Wheel macro
The wheel macro receives a prefix such as `front_left`, looks up the matching joint configuration, creates a link and inertial block, calls the corresponding geometry macro, defines a cylindrical collision shape, then creates a continuous joint with origin and axis. A cylinder is used for wheel collision because faceted mesh geometry is a poor rolling surface.

Wheel effort/velocity limits are unknown and represented as zero in YAML. The Xacro omits those limits rather than inventing motor specifications.

### Inertial properties
Each physical link may have mass (kg), centre of mass (metres in link frame), and inertia tensor (kg·m²). Inertia describes resistance to angular acceleration; it is not a visual property. The repository marks values as datasheet, estimate, or placeholder. The model's documented total mass is about 2.5984 kg, but it is not a measured final rover weight.

### Geometry Xacro
`rescue_rover_geometry.xacro` is generated from CAD export. It declares materials and macros referencing visual and collision STL files. Visual geometry is for rendering; collision geometry is for physics. The geometry file says its meshes are already in their link frames and in metres. Avoid hand-editing generated geometry unless the generator/source is also updated.

## 2. Simulation and ros2_control

### `rescue_rover.ros2_control.xacro`
Declares the Gazebo Sim hardware system using `gz_ros2_control/GazeboSimSystem`. Four wheels expose velocity command interfaces and position/velocity state interfaces. The camera tilt joint exposes a position command interface and position/velocity state interfaces.

A command interface is written by a controller. A state interface is read by a controller. In this repository, Gazebo supplies these interfaces; they do not mean physical encoders or an MCU are connected.

### `rescue_rover.gazebo.xacro`
Adds wheel contact properties and LiDAR, camera, and IMU sensors. The camera is created only when horizontal FOV and image dimensions are non-zero. Current `sensors.yaml` values are non-zero (640×480, 60° horizontal FOV, 30 Hz), so the camera is enabled with provisional settings.

The file declares `wheel_mu1` and `wheel_mu2` arguments, but the current wheel-contact macro writes 1.0 directly. Those arguments are not functioning tuning parameters until the source is fixed.

### YAML files
- `joints.yaml`: wheel dimensions, joint parent/child, xyz/rpy, axes, limits, damping, friction.
- `physical_properties.yaml`: link mass, centre of mass, inertia, and confidence tier.
- `sensors.yaml`: sensor model notes, topics, rates, ranges, and provisional values.
- `controllers.yaml`: controller manager, diff drive, and camera tilt controller.
- `gz_bridge.yaml`: Gazebo-to-ROS message names, types, and directions.

## 3. Launch files

### `gazebo.launch.py`
Finds the installed package share directory, expands Xacro with simulation enabled, starts Gazebo Sim, starts robot_state_publisher, starts ros_gz_bridge, spawns the robot from `robot_description`, then uses process-exit event handlers to start joint_state_broadcaster and the drive/tilt controllers. Controller startup ordering matters because the controller manager is created by the Gazebo ros2_control plugin when the model is loaded.

### `display.launch.py`
Expands the model with simulation disabled, starts robot_state_publisher and joint_state_publisher_gui, then opens RViz. It is for inspecting the robot without Gazebo simulation plugins. Do not start a second robot_state_publisher for the same robot while Gazebo launch is already publishing its TF.

### Vision/dashboard launch files
They declare ROS parameters and pass them to their Python executables. The algorithms live in the Python nodes, not in the launch files.

## 4. Vision node: `contour_processor.py`

Imports include OpenCV (`cv2`), ROS 2 Python (`rclpy`, `Node`), CvBridge, and Image/String message types.

The constructor names the node, declares configurable topic names and thresholds, reads those values, creates a CvBridge, subscribes to the raw image topic, and creates processed-image and status publishers. A subscription registers a callback; ROS invokes `image_callback()` when an Image message arrives.

The callback:
1. Converts the ROS Image to a BGR OpenCV array.
2. Logs and returns if CvBridge conversion fails.
3. Converts BGR to grayscale.
4. Applies a 5×5 Gaussian blur.
5. Reads Canny thresholds and minimum contour area from parameters.
6. Runs `cv2.Canny()`.
7. Finds external contours using `cv2.findContours()`.
8. Filters contours by `cv2.contourArea()`.
9. Draws axis-aligned rectangles and area labels for accepted contours.
10. Converts the annotated frame back to a ROS Image.
11. Copies the original header to preserve timestamp/frame metadata.
12. Publishes the image and a String such as `detected=2`.

Canny finds edges; contours group boundaries; bounding rectangles enclose boundaries. None of these operations understands semantic labels such as person, victim, wall, or obstacle.

## 5. Dashboard ROS node: `dashboard_node.py`

### FrameStore
FrameStore is shared state between the ROS thread and HTTP server threads. It holds raw/processed JPEGs, timestamps, detection status, velocity commands, dead-man time, emergency-stop state, and autonomous state. A threading.Lock protects shared data from concurrent access.

### DashboardNode initialization
The node declares topic and behaviour parameters. It subscribes to raw and processed camera images, detection status, LaserScan, and Odometry. It publishes TwistStamped commands. A 0.05 s timer runs the command watchdog (20 Hz); a 0.1 s timer checks LiDAR freshness.

### Image callbacks
Each image callback converts ROS Image to BGR, encodes JPEG, and stores bytes in FrameStore. The HTTP server later reads the bytes for the browser stream.

### Odometry callback
Extracts x/y and converts the orientation quaternion into yaw. The resulting heading is used to complete turns.

### LiDAR sectors
The node walks through `scan.ranges`, checks finite values against sensor min/max range, computes each ray angle, adds the configured LiDAR yaw, and wraps the angle. It calculates a front minimum and left/right medians. Invalid/no-return measurements are treated as range_max for sector decisions; valid_count is tracked separately.

### Navigation state
The controller stores:
- Whether an intersection is latched.
- The odometry position where it was detected.
- A target yaw while turning.
- A turn counter.

It releases the intersection latch after 2 m of odometry movement. It prefers right at junctions, otherwise may continue forward or take left. When the front is too close, it chooses an open side or turns around. In corridors, it adjusts angular velocity from right-side distance and reduces forward speed when front clearance is shorter.

This is a hand-written reactive rule set, not a general planner.

### Watchdogs
The autonomy watchdog commands zero when no LiDAR scan has arrived for over 0.5 s. The command watchdog publishes zero if emergency stop is active or the command timestamp is stale. It publishes `TwistStamped` with frame `base_footprint`, `linear.x`, and `angular.z`.

The node clamps autonomous speed to 0.02–0.12 m/s. However, the declared `max_linear` and `max_angular` parameters are not used to clamp manual commands.

## 6. HTTP server: `dashboard_server.py`

The server uses Python's built-in `http.server`; it does not use Flask or FastAPI.

GET routes:
- `/` and `/index.html`: return the HTML template.
- `/status`: return JSON status.
- `/stream/raw` and `/stream/processed`: return multipart MJPEG streams.

POST routes:
- `/control`: accepts manual velocity or emergency-stop/reset requests.
- `/autonomous`: starts/stops reactive navigation.

MJPEG is a long HTTP response containing repeated JPEG frames separated by multipart boundaries.

## 7. Browser: `templates/index.html`

The JavaScript polls `/status` once per second, sends JSON commands with `fetch()`, refreshes held manual commands every 100 ms, and sends zero velocity when a control is released. Keyboard handlers map WASD/arrow keys to motion. Pointer handlers support buttons and the virtual joystick. The emergency-stop button latches/resets the software stop. The autonomous button calls the `/autonomous` endpoint.

The browser is a control client. The ROS publisher and watchdog are in `dashboard_node.py`.

## 8. Legacy and generated files

- `rescue_rover.urdf` is generated/expanded; edit Xacro, not this output.
- `rescue_rover_geometry.xacro` is generated from CAD; update its source/generator when changing geometry.
- `rescue_rover_native_control.xacro` contains old Ignition Fortress joint-controller plugin names. The active top-level Xacro does not include it.
- `build/` and `install/` are generated colcon outputs.
