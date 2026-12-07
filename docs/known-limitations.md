# Audit Findings, Limitations, and Validation Status

## Audit scope
The source review covered the root README, package manifests/setup files, Xacro/URDF, launch files, controller/sensor YAML, vision node, dashboard node, HTTP server, browser template, CAD-derived documentation, and simulation smoke-test script. This review did not execute ROS 2, Gazebo, RViz, or the dashboard live; it does not claim a new runtime test pass.

## Confirmed implementation
- Three ROS 2 packages: `rescue_rover_description`, `rescue_rover_vision`, and `rescue_rover_dashboard`.
- The existing CAD validation report describes 11 links and 10 joints.
- Four continuous wheel joints, one camera tilt revolute joint, fixed LiDAR and IMU frames.
- Active simulation Xacro uses Gazebo Sim and gz_ros2_control.
- Bridge config maps /clock, /scan, /imu, /camera/image_raw, and /camera/camera_info.
- Vision node uses grayscale, blur, Canny, external contours, area threshold, rectangles, and contour count.
- Dashboard subscribes to camera, LiDAR, and odometry topics and publishes TwistStamped commands.
- Dashboard includes manual controls, software emergency-stop latch, dead-man timeout, and local reactive navigation.

## Validation report caveat
The existing `rescue_rover_description/docs/validation_report.md` says 50 checks passed, 0 failed, and 9 were not run. It explicitly says checks were performed offline on Windows without ROS 2 or Gazebo. Static checks do not demonstrate that the rover spawned, moved, received live sensor messages, or loaded controllers in Gazebo.

The report also contains stale camera assertions. It says the camera was absent because FOV/resolution were zero. Current `config/sensors.yaml` contains non-zero provisional values (1.047197551 rad, 640×480, 30 Hz), and current Gazebo Xacro creates the camera when those values are non-zero. Re-run camera checks before treating the old report as current.

## Source inconsistencies and risks

| Finding | Source evidence | Required action |
|---|---|---|
| Camera notes are stale | sensors.yaml enables a provisional 640×480, 60° camera at 30 Hz; older sensor notes say it is switched off | Update notes and verify on target runtime |
| Validation camera rows are stale | Existing report says camera absent with zero FOV/resolution | Re-run static checks against current YAML |
| Gazebo launch docstring is stale | gazebo.launch.py comment says Fortress; active launch uses ros_gz_sim and gz_ros2_control | Update comment to match active target |
| Wheel friction args are unused | gazebo Xacro declares wheel_mu1/wheel_mu2 but wheel_contact writes 1.0 directly | Wire arguments into tags or remove them |
| Manual speed caps are not enforced | max_linear/max_angular are declared but unused in command path | Clamp commands server-side and test |
| Legacy native control | rescue_rover_native_control.xacro uses Ignition Fortress plugin names and is not included by active top-level Xacro | Keep labelled legacy or remove after confirming no dependency |
| Circuit diagram path is absent | Previous README referenced hardware/bot_circuit_diagram.jpg; current repository root has no hardware directory | Do not claim it is included |
| Root textbook absent before this update | CAD notes were nested under description package | Root docs now provides the learning guide |

## Control and odometry limitations
`controllers.yaml` sets `open_loop: true` for diff_drive_controller. Odometry is therefore derived from commanded motion rather than closed-loop wheel encoder feedback. Wheel state interfaces are declared, but that does not make odometry encoder-closed-loop.

Wheel effort and velocity limits are zero in joints.yaml to mean unknown. The Xacro omits those limits. Do not infer motor torque or safe maximum speed from the simulation.

The dashboard declares max_linear and max_angular but does not apply them. The HTTP server clamps normalized input values to [-1, 1], but caller-provided scale values are not capped at a configured physical speed. Fix this before considering physical control.

The emergency stop is a software state that sends zero velocity over ROS. It is not a safety-rated physical circuit and cannot guarantee stopping if ROS, computer, network, controller, or motor driver fails.

## Navigation limitations
- No SLAM map, saved occupancy grid, SLAM Toolbox, or Nav2.
- Uses front/left/right sectors, not a global occupancy map.
- Uses odometry yaw and position; intersection latch releases after 2 m of odometry movement.
- Waits for three scans with at least 12 valid range returns, but does not independently verify angular coverage of every scan.
- Does not prove every city street/block has been explored.

The right-hand rule is useful for bounded maze experiments, not a general solution for arbitrary city layouts.

## Vision limitations
The node finds contours; it does not identify people/victims, classify objects, track them, estimate distance, or run a neural network. Dashboard detection status is a contour count.

## CAD and sensor uncertainties
- Camera model is unconfirmed; current image settings are provisional.
- LiDAR frame yaw of pi is an assumption; verify sensor zero direction physically.
- IMU model and axes are not confirmed.
- LiDAR noise standard deviation is provisional.
- No mass values are weighed; values are datasheet, estimate, or placeholder.
- Gearmotor torque and no-load speed are unknown.
- Native CAD assembly files are not included; STL exports are present.
- Assembly has no robotic arm, gripper, camera pan joint, or separate wheel encoder parts.

## Security
The dashboard binds to 0.0.0.0:8000 and has no authentication or TLS. Anyone who can reach the port may be able to view streams and send control requests. Keep it on a trusted network; do not port-forward it or expose it publicly. Consider localhost-only binding when remote access is unnecessary.

## Repository hygiene
The repository contains generated `rescue_rover_ws/build` and `install` directories. They are not source code. Add a root .gitignore for build/install/log, Python cache, and editor files. Note that .gitignore does not untrack files already committed; remove existing generated artifacts in a separate cleanup commit after confirming the source tree builds from a clean checkout.

## Hardware integration gap
There is no STM32 firmware, serial/CAN/micro-ROS bridge, real motor driver interface, or hardware implementation in this repository. The active plugin is GazeboSimSystem. The legacy native_control Xacro is not firmware.

## Recommended engineering priorities
1. Run on target ROS 2 Jazzy + Gazebo Harmonic and record real launch/test output.
2. Re-run camera static checks and update validation_report.md.
3. Wire wheel friction arguments correctly.
4. Enforce explicit manual velocity limits.
5. Decide whether HTTP should bind to localhost by default.
6. Verify LiDAR orientation and camera specs from physical hardware.
7. Measure gearmotor speed/torque and add limits.
8. Implement encoder feedback before claiming closed-loop odometry.
9. Design a physical emergency-stop circuit before hardware autonomy.
10. Add SLAM and map-based navigation only after odometry and sensor frames are reliable.
