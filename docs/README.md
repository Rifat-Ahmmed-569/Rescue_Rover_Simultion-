# rescue_rover_description - simulation package

URDF/xacro model, meshes and Gazebo configuration of the 4WD rescue rover, generated from the approved
Fusion 360 assembly `Rover_v2_ROS` on 2026-12-07. This folder is a complete ROS 2 package: its name is
`rescue_rover_description`, whatever the folder is called.

**Target: ROS 2 Jazzy Jalisco with Gazebo Harmonic (gz-sim 8)**, through `ros_gz_sim`, `ros_gz_bridge` and
`gz_ros2_control`, on Ubuntu 24.04. No Gazebo Classic plugin (`libgazebo_ros_*`) is used anywhere.

**Status: generated and checked offline on a Windows PC without ROS 2 or Gazebo.** The xacro files expand, the
URDF parses and the frames, meshes, inertia and collision shapes were checked against the CAD
(`docs/validation_report.md`). `check_urdf`, RViz and Gazebo have **not** been run. Treat the first launch on
Linux as the first real test.

## The model

![Visual meshes and collision shapes] <img width="2000" height="820" alt="image" src="https://github.com/user-attachments/assets/e3b15fb3-e017-46b8-b904-462833c6bf48" />


*Drawn offline from `urdf/rescue_rover.urdf` by placing every mesh with the joint origins. It is not an RViz or
Gazebo screenshot.*

11 links, 10 joints: four continuous wheel joints, one revolute camera tilt joint, five fixed joints.

```
base_footprint
  base_link                    fixed       chassis, deck, electronics, batteries, LiDAR riser, tilt cheeks, servo
    front_left_wheel_link      continuous  axis 0 1 0
    front_right_wheel_link     continuous  axis 0 1 0
    rear_left_wheel_link       continuous  axis 0 1 0
    rear_right_wheel_link      continuous  axis 0 1 0
    lidar_link                 fixed       RPLIDAR A1M8 rotation axis, at scan-plane height
    camera_tilt_link           revolute    axis 0 1 0, -0.5236 to 1.0472 rad, positive = lens down
      camera_link              fixed       lens centre, +X out of the lens
        camera_optical_frame   fixed       z forward, x right, y down
    imu_link                   fixed       at the magnetometer module
```

Total mass 2.598 kg: 195 g from datasheets, 1416 g estimated, 987 g placeholders. **Nothing
has been weighed.** Every body's mass and its basis are in `docs/mass_breakdown.csv`.

The approved assembly has **no camera pan joint, no robotic arm and no gripper**: the camera head is tilt-only
and the upper deck is rigidly part of `base_link`. The model does not invent joints for them.

## Folder map

| Path | Content |
|---|---|
| `urdf/rescue_rover.xacro` | the mechanical model: links, joints, inertia. Reads its numbers from `config/` |
| `urdf/rescue_rover_geometry.xacro` | generated: visual and collision meshes of every link |
| `urdf/rescue_rover.ros2_control.xacro` | simulation only: `gz_ros2_control` interfaces |
| `urdf/rescue_rover.gazebo.xacro` | simulation only: wheel friction, LiDAR, camera, IMU, control plugin |
| `urdf/rescue_rover.urdf` | the xacro expanded with `sim:=false`, for tools that want a plain URDF |
| `meshes/visual/` | 31 STL files, 161 694 triangles: detailed, one per link and colour |
| `meshes/collision/` | 18 STL files, 1 576 triangles: convex hulls of the real parts |
| `config/joints.yaml` | frames, axes, limits. Every value is marked cad / specified / assumption / missing |
| `config/physical_properties.yaml` | mass, centre of mass and inertia of every link, with the share of each basis |
| `config/sensors.yaml` | what the simulated LiDAR, camera and IMU report, kept apart from the geometry |
| `config/controllers.yaml` | `diff_drive_controller`, `joint_state_broadcaster`, camera tilt position controller |
| `config/gz_bridge.yaml` | `ros_gz_bridge` topics |
| `launch/display.launch.py` | RViz with a slider for the tilt joint |
| `launch/gazebo.launch.py` | Gazebo Harmonic, controllers and bridge |
| `worlds/` | `empty.sdf` and `walled.sdf` (4 x 4 m room) |
| `scripts/sim_smoke_test.py` | drives 1 m, turns 360 degrees, sweeps the tilt and checks `/scan` for self-returns |
| `docs/` | link and joint reference, frames, sensor mounting, mesh inventory, physical properties, assumptions, validation report |

## Build

```bash
mkdir -p ~/ros2_ws/src
cp -r simulation ~/ros2_ws/src/rescue_rover_description      # or: ln -s <repo>/simulation ~/ros2_ws/src/rescue_rover_description
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
chmod +x src/rescue_rover_description/scripts/sim_smoke_test.py   # the package was written on Windows: no executable bit
colcon build --packages-select rescue_rover_description --symlink-install
source install/setup.bash
```

`package.xml` still carries placeholder maintainer and licence fields: set them before you publish.
`.gitattributes` keeps the text files of this package on LF line endings when they are committed from Windows.

## First checks on Linux

```bash
# 1. the model itself
xacro $(ros2 pkg prefix rescue_rover_description)/share/rescue_rover_description/urdf/rescue_rover.xacro > /tmp/rescue_rover.urdf
check_urdf /tmp/rescue_rover.urdf

# 2. RViz: meshes on their frames, tilt slider
ros2 launch rescue_rover_description display.launch.py

# 3. Gazebo Harmonic
ros2 launch rescue_rover_description gazebo.launch.py                 # empty world
ros2 launch rescue_rover_description gazebo.launch.py world:=walled   # 4 x 4 m room

# 4. drive and tilt
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -p stamped:=true -r cmd_vel:=/diff_drive_controller/cmd_vel
ros2 topic pub --once /camera_tilt_controller/commands std_msgs/msg/Float64MultiArray "{data: [0.5]}"

# 5. the scripted test, in a second terminal while the empty world of step 3 is running
ros2 run rescue_rover_description sim_smoke_test.py
```

## Launch arguments

| Argument | Default | Meaning |
|---|---|---|
| `world` | `empty` | `empty` or `walled` |
| `lidar_yaw` | `config` | yaw of `lidar_link` in rad; `config` takes it from `config/joints.yaml` |
| `wheel_mu1`, `wheel_mu2` | `1.0` | tyre friction (Gazebo default; not measured) |
| `camera_hfov`, `camera_width`, `camera_height` | `config` | camera field of view (rad) and image size (px) |

The xacro file itself also takes `wheel_radius`, `wheel_width` and `track`, each defaulting to the CAD value
in `config/joints.yaml`.

## Verified values and estimates

Every number carries its source.

* `config/joints.yaml`: `cad` (measured in the Fusion assembly), `specified` (given in the brief),
  `assumption`, `missing`.
* `config/physical_properties.yaml` and `docs/physical_properties.md`: mass by `datasheet`, `estimate` and
  `placeholder`, per link. Centres of mass and inertia tensors are computed from the CAD geometry with these
  masses, so they are as good as the masses are.
* `config/sensors.yaml`: `datasheet`, `specified`, `provisional`, `missing`.

What is missing is left out of the model, not guessed:

* **Wheel motors**: no effort or velocity limit (gearmotor not identified). The simulated wheels are as strong
  as the controller asks.
* **Camera**: field of view and resolution are not known, so the camera sensor is **not created** until you
  give them (`config/sensors.yaml` or the launch arguments).
* **Joint damping and friction**: not measured, not set.
* **IMU noise**: none set.
* **LiDAR zero direction**: assumed on the motor-pod side (`lidar_yaw` = pi). Check it against a real scan.

The full list is in `docs/assumptions_and_missing_data.md`.

## Topics

| Topic | Type | Source |
|---|---|---|
| `/scan` | `sensor_msgs/msg/LaserScan` | LiDAR, 360 samples, 0.15 to 12 m, 5.5 Hz |
| `/imu` | `sensor_msgs/msg/Imu` | IMU at `imu_link`, 100 Hz |
| `/camera/image_raw`, `/camera/camera_info` | `sensor_msgs/msg/Image`, `CameraInfo` | camera, once enabled |
| `/clock` | `rosgraph_msgs/msg/Clock` | Gazebo |
| `/diff_drive_controller/cmd_vel` | `geometry_msgs/msg/TwistStamped` | drive command |
| `/camera_tilt_controller/commands` | `std_msgs/msg/Float64MultiArray` | tilt angle in rad |

The sensor topic names are the ones given in the project brief. The controller topics are the defaults of the
ros2_controllers of Jazzy.

## Changing the model

Edit the YAML files, not the xacro. After a change to `config/joints.yaml` or
`config/physical_properties.yaml`, regenerate the plain URDF:

```bash
xacro urdf/rescue_rover.xacro sim:=false > urdf/rescue_rover.urdf
```

Meshes, frames and inertia are generated from the CAD by `cad/export_tools/build_simulation.py` in the project
this package came from. If the CAD changes, regenerate them there; do not edit
`urdf/rescue_rover_geometry.xacro` or `config/physical_properties.yaml` by hand.

## Redistribution

`meshes/visual/lidar_link__*.stl` are made from SLAMTEC's CAD model of the RPLIDAR A1M8. Check SLAMTEC's terms
before publishing them in a public repository.
