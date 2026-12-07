# Validation report

Checked offline on a Windows PC with the Python packages `xacro`, `urdf_parser_py`, `numpy` and `scipy`.
ROS 2 and Gazebo are not installed there, so nothing in this report is a simulation result.

**50 passed, 0 failed, 9 not run.**

| Group | Check | Status | Detail |
|---|---|---|---|
| xacro | rescue_rover.xacro expands (sim:=false) | PASS | 532 lines |
| xacro | urdf/rescue_rover.urdf written from the expansion | PASS | 22000 bytes |
| xacro | rescue_rover.xacro expands (sim:=true) | PASS | 22233 characters |
| xacro | simulation URDF uses Gazebo Sim plugins only, no Gazebo Classic plugin | PASS | gz_ros2_control-system, GazeboSimSystem, gpu_lidar, imu |
| xacro | camera sensor is absent while its field of view and resolution are unknown | PASS | config/sensors.yaml has 0 for all three |
| xacro | camera sensor appears when field of view and resolution are given | PASS | test values only: 1.2 rad, 640 x 480 |
| xacro | arguments reach the URDF (wheel radius, width, track, friction, rates, lidar yaw) | PASS |  |
| urdf | rescue_rover.urdf parses with urdf_parser_py | PASS | 11 links, 10 joints, root base_footprint |
| urdf | check_urdf (urdfdom) | NOT RUN | ROS 2 is not installed on this PC |
| urdf | link tree: 11 links, 10 joints, exactly the documented parent and child relations | PASS |  |
| urdf | joint types: 4 continuous, 1 revolute, 5 fixed | PASS | {"fixed": 5, "continuous": 4, "revolute": 1} |
| urdf | four wheel joints continuous about +Y | PASS |  |
| urdf | wheel joints carry no invented effort, velocity, damping or friction value | PASS | gearmotor not identified: config/joints.yaml has 0 = not set |
| urdf | camera_tilt_joint: axis +Y, -30 to +60 deg, effort 0.2 N m, velocity 5 rad/s | PASS | lower -0.5236 upper 1.0472 rad |
| urdf | camera_optical_frame rpy = -pi/2, 0, -pi/2 | PASS | [-1.570796, 0.0, -1.570796] |
| frames | URDF link origins equal the Fusion link component origins | PASS | largest difference 1.39e-17 m over 11 links |
| frames | URDF link axes equal the Fusion component axes (lidar_link turned by its documented yaw) | PASS | lidar yaw 3.141593 rad (assumption); differing: none |
| frames | wheel frames parallel to base_link, so a positive velocity drives forward | PASS |  |
| frames | wheel collision cylinders touch the ground plane of base_footprint | PASS | axle height 0.0325 m, cylinder radius 0.0325 m |
| frames | positive camera tilt lowers the lens | PASS |  |
| meshes | every mesh path in the URDF resolves to a file of the package | PASS | 31 visual meshes, 18 collision meshes, 4 wheel cylinders; missing: none |
| meshes | every mesh file of the package is used by the URDF | PASS | 49 files on disk; unused: none |
| meshes | mesh paths are package-relative; no absolute path in the URDF | PASS | 0 absolute paths |
| meshes | visual meshes placed by the URDF land on the Fusion geometry (units, link frames, lidar yaw) | PASS | largest difference to the Fusion tessellation 0.0000 mm (base_link); same vertex count in every link |
| meshes | placed meshes against the bounding boxes Fusion reports for the solids | PASS | largest difference 0.401 mm (lidar_link); the boxes of the A1M8 vendor solids are up to 3.7 mm looser than the solids themselves |
| meshes | visual meshes are readable and finite | PASS | 31 files, 161694 triangles |
| collision | every collision mesh is a closed convex shape | PASS | 18 meshes, 1576 triangles; failing: none |
| collision | collision meshes stay inside the CAD envelope of their link | PASS | outside: none |
| collision | no overlap between collision shapes of different links, tilt swept -30 to +60 deg | PASS | 24 near pairs checked; closest: lidar_riser / a1m8 -0.00 mm; chassis_plate / front_left_wheel_link/cylinder 3.00 mm; chassis_plate / front_right_wheel_link/cylinder 3.00 mm; chassis_plate / rear_right_wheel_link/cylinder 3.00 mm; chassis_plate / rear_left_wheel_link/cylinder 3.00 mm; top_deck / camera_head 3.19 mm at -30.0 deg |
| inertia | every link with mass has a positive-definite tensor that obeys the triangle inequality | PASS | 9 links with mass, total 2.5984 kg |
| inertia | inertial frames are parallel to the chassis axes the tensors are written in | PASS | includes lidar_link, whose frame is yawed |
| inertia | URDF total mass equals the per-body mass table | PASS | 2.5984 kg in the URDF (link masses rounded to 0.1 g), 2.59833 kg in docs/mass_breakdown.csv |
| inertia | centre of gravity from the URDF equals the one from the per-body table | PASS | URDF (2.52, 0.46, 84.48) mm, table (2.54, 0.45, 84.49) mm |
| inertia | every mass is labelled datasheet, estimate or placeholder; none is a weighed value | PASS | datasheet 195.4 g, estimate 1415.9 g, placeholder 987.0 g |
| tilt | camera head stays at least 3 mm above the deck over -30 to +60 deg | PASS | lowest point 3.19 mm above the deck at -30.0 deg |
| tilt | LiDAR scan plane at least 10 mm above the camera head at any tilt | PASS | head top 190.35 mm at +52.5 deg, scan plane 201.0 mm, margin 10.65 mm |
| lidar | ray sweep: no return from the robot's own parts between 0.15 m and 12 m | PASS | 399600 rays: 3600 per turn, scan plane tipped by -1.5, 0 and +1.5 deg (datasheet flatness), 37 camera tilt poses; self-returns: 0 |
| lidar | the sensor's own body lies inside its 0.15 m minimum range | PASS | largest radius 61.6 mm |
| config | the five configuration files are valid YAML | PASS | controllers.yaml, gz_bridge.yaml, joints.yaml, physical_properties.yaml, sensors.yaml |
| config | diff drive controller: wheel joints exist, left and right are on the correct side | PASS |  |
| config | controller wheel separation and radius equal the URDF values | PASS | separation 0.1920 m, radius 0.0325 m |
| config | controller carries no invented speed or acceleration limit | PASS |  |
| config | ros2_control: four velocity-driven wheel joints and one position-driven tilt joint | PASS |  |
| config | bridge topics are the ones given in the brief | PASS | /camera/camera_info, /camera/image_raw, /clock, /imu, /scan |
| config | LiDAR sensor: 360 samples, 0.15 to 12 m, 5.5 Hz, on lidar_link | PASS |  |
| config | launch files and test script compile as Python | PASS | display.launch.py, gazebo.launch.py, sim_smoke_test.py |
| config | world empty.sdf is well-formed and loads the physics, sensors and IMU systems | PASS | gz-sim-physics-system, gz-sim-user-commands-system, gz-sim-scene-broadcaster-system, gz-sim-sensors-system, gz-sim-imu-system, gz-sim-contact-system |
| config | world walled.sdf is well-formed and loads the physics, sensors and IMU systems | PASS | gz-sim-physics-system, gz-sim-user-commands-system, gz-sim-scene-broadcaster-system, gz-sim-sensors-system, gz-sim-imu-system, gz-sim-contact-system |
| config | package.xml and CMakeLists.txt name the package and install every folder it has | PASS | urdf, meshes, config, launch, worlds, rviz |
| config | text files use LF line endings (the package is built on Linux) | PASS |  |
| config | test script starts with a Python 3 shebang | PASS |  |
| rviz | RViz: meshes on their frames, TF tree, tilt slider | NOT RUN | no ROS 2 on this PC; replaced by the frame and mesh-placement checks above |
| gazebo | Gazebo Harmonic: model spawns and settles on four wheels | NOT RUN | no Gazebo on this PC; run launch/gazebo.launch.py and scripts/sim_smoke_test.py on ROS 2 Jazzy |
| gazebo | Gazebo Harmonic: drives a 1 m straight line | NOT RUN | no Gazebo on this PC; run launch/gazebo.launch.py and scripts/sim_smoke_test.py on ROS 2 Jazzy |
| gazebo | Gazebo Harmonic: turns 360 deg in place | NOT RUN | no Gazebo on this PC; run launch/gazebo.launch.py and scripts/sim_smoke_test.py on ROS 2 Jazzy |
| gazebo | Gazebo Harmonic: /scan free of self-returns | NOT RUN | no Gazebo on this PC; run launch/gazebo.launch.py and scripts/sim_smoke_test.py on ROS 2 Jazzy |
| gazebo | Gazebo Harmonic: tilt sweep without collision | NOT RUN | no Gazebo on this PC; run launch/gazebo.launch.py and scripts/sim_smoke_test.py on ROS 2 Jazzy |
| gazebo | Gazebo Harmonic: controllers load and activate | NOT RUN | no Gazebo on this PC; run launch/gazebo.launch.py and scripts/sim_smoke_test.py on ROS 2 Jazzy |
| gazebo | Gazebo Harmonic: ros_gz_bridge delivers /scan, /imu, /clock | NOT RUN | no Gazebo on this PC; run launch/gazebo.launch.py and scripts/sim_smoke_test.py on ROS 2 Jazzy |

## Not run

`check_urdf`, RViz and every Gazebo item need ROS 2 Jazzy and Gazebo Harmonic. On Linux:

```bash
xacro urdf/rescue_rover.xacro > /tmp/rescue_rover.urdf && check_urdf /tmp/rescue_rover.urdf
ros2 launch rescue_rover_description display.launch.py
ros2 launch rescue_rover_description gazebo.launch.py world:=walled
ros2 run rescue_rover_description sim_smoke_test.py
```

Reproduce this report: `python cad/export_tools/verify_simulation_package.py` in the project the package was
exported from.
