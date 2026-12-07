# Links and joints

Source: Fusion 360 assembly `Rover_v2_ROS`. Each URDF link is one top-level component of that assembly, and
each URDF joint is one as-built joint. Units: metres, radians, kilograms.

## Link tree

```
base_footprint
└─ base_link                  fixed
   ├─ front_left_wheel_link   continuous, axis 0 1 0
   ├─ front_right_wheel_link  continuous, axis 0 1 0
   ├─ rear_left_wheel_link    continuous, axis 0 1 0
   ├─ rear_right_wheel_link   continuous, axis 0 1 0
   ├─ lidar_link              fixed
   ├─ camera_tilt_link        revolute, axis 0 1 0
   │  └─ camera_link          fixed
   │     └─ camera_optical_frame  fixed
   └─ imu_link                fixed
```

## Links

| Link | Contains | Mass kg | Visual | Collision |
|---|---|---|---|---|
| base_footprint | ground projection of the chassis centre; no geometry | 0 (frame only) | none | none |
| base_link | all rigid structure: base plate, deck, posts, bumpers, panels, batteries, electronics, LiDAR riser, tilt cheeks, tilt servo body, gearmotors | 2.0936 | 10 files, 87260 triangles | 16 convex meshes |
| front_left_wheel_link | rim, TPU tyre, motor output shaft, hub set screw and nut | 0.0427 | 3 files, 3020 triangles | cylinder r 0.0325 x 0.022 |
| front_right_wheel_link | rim, TPU tyre, motor output shaft, hub set screw and nut | 0.0427 | 3 files, 3020 triangles | cylinder r 0.0325 x 0.022 |
| rear_left_wheel_link | rim, TPU tyre, motor output shaft, hub set screw and nut | 0.0427 | 3 files, 3020 triangles | cylinder r 0.0325 x 0.022 |
| rear_right_wheel_link | rim, TPU tyre, motor output shaft, hub set screw and nut | 0.0427 | 3 files, 3020 triangles | cylinder r 0.0325 x 0.022 |
| lidar_link | RPLIDAR A1M8 with its four foot screws; origin on the rotation axis at scan-plane height | 0.1723 | 4 files, 59278 triangles | 1 convex mesh |
| camera_tilt_link | camera cradle, top clamp, servo horn, idle axle pin, spacer, collar and their screws | 0.0579 | 2 files, 2492 triangles | 1 convex mesh |
| camera_link | webcam placeholder; origin at the lens centre, +X out of the lens | 0.1000 | 1 file, 184 triangles | none |
| camera_optical_frame | optical frame of the camera; no geometry | 0 (frame only) | none | none |
| imu_link | magnetometer module on its spacer with two nylon screws | 0.0038 | 2 files, 400 triangles | none |

The upper deck, the LiDAR riser and both tilt cheeks are bolted to the chassis, so they are part of
`base_link` and not separate links.

## Joints

| Joint | Type | Parent -> child | Origin xyz in parent, m | rpy, rad | Axis | Source |
|---|---|---|---|---|---|---|
| base_footprint_joint | fixed | base_footprint -> base_link | 0.0000, 0.0000, 0.0325 | 0, 0, 0 | - | cad |
| front_left_wheel_joint | continuous | base_link -> front_left_wheel_link | 0.0700, 0.0960, 0.0000 | 0, 0, 0 | 0 1 0 | cad |
| front_right_wheel_joint | continuous | base_link -> front_right_wheel_link | 0.0700, -0.0960, 0.0000 | 0, 0, 0 | 0 1 0 | cad |
| rear_left_wheel_joint | continuous | base_link -> rear_left_wheel_link | -0.0700, 0.0960, 0.0000 | 0, 0, 0 | 0 1 0 | cad |
| rear_right_wheel_joint | continuous | base_link -> rear_right_wheel_link | -0.0700, -0.0960, 0.0000 | 0, 0, 0 | 0 1 0 | cad |
| lidar_joint | fixed | base_link -> lidar_link | 0.0000, 0.0000, 0.1685 | 0, 0, 3.1416 | - | position cad, yaw assumed |
| camera_tilt_joint | revolute | base_link -> camera_tilt_link | 0.0800, 0.0000, 0.1250 | 0, 0, 0 | 0 1 0 | cad |
| camera_joint | fixed | camera_tilt_link -> camera_link | 0.0205, 0.0000, 0.0000 | 0, 0, 0 | - | cad (placeholder webcam) |
| camera_optical_joint | fixed | camera_link -> camera_optical_frame | 0, 0, 0 | -1.5708, 0, -1.5708 | - | convention |
| imu_joint | fixed | base_link -> imu_link | -0.1000, 0.0580, 0.1013 | 0, 0, 0 | - | position cad, axes assumed |

The numbers live in `config/joints.yaml`; `urdf/rescue_rover.xacro` reads them from there.

## Joint limits and motion

| Joint | Motion | Range | Sign | How the range was established | Effort and velocity |
|---|---|---|---|---|---|
| four wheel joints | continuous rotation about +Y | unlimited | positive rolls the rover forward | checked in Fusion: +30 deg on each as-built joint is a right-handed rotation about +Y | effort and velocity: not set, gearmotor not identified |
| camera_tilt_joint | rotation about +Y | -0.5236 to +1.0472 rad (-30 to +60 deg) | positive lowers the lens | interference sweep in Fusion in 2.5 deg steps: no contact; 3.19 mm above the deck at -30 deg; highest point 190.35 mm at +52.5 deg | effort 0.2 N m, velocity 5 rad/s as given in the project brief |

No damping or friction is set on any joint: none has been measured.

## Not in this assembly

* Camera pan joint: the pan stage was removed from the design; the camera tilts only.
* Robotic arm and gripper: the approved assembly contains neither, so the model has no such links or joints.
* Wheel encoders: only an optional envelope on each gearmotor is modelled; joint states come from ros2_control.
