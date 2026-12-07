# Coordinate frames

* REP-103: +X forward, +Y left, +Z up. URDF units are metres and radians; the CAD is in millimetres.
* The Fusion document is Z-up, so no axis conversion is applied: CAD millimetres are divided by 1000.
* World origin: on the ground under the chassis centre. `base_footprint` sits there.
* `base_link`: chassis centre at wheel-axle height, 32.5 mm above the ground.
* Every mesh is exported in its own link frame, so all mesh origins in the URDF are zero.
* Home pose: all joints at 0. The table is for the home pose.

| Frame | Origin above the ground point, mm | Origin in base_link, m | Axes |
|---|---|---|---|
| base_footprint | 0.0, 0.0, 0.0 | 0.0000, 0.0000, -0.0325 | parallel to base_link |
| base_link | 0.0, 0.0, 32.5 | 0.0000, 0.0000, 0.0000 | parallel to base_link |
| front_left_wheel_link | 70.0, 96.0, 32.5 | 0.0700, 0.0960, 0.0000 | parallel to base_link |
| front_right_wheel_link | 70.0, -96.0, 32.5 | 0.0700, -0.0960, 0.0000 | parallel to base_link |
| rear_left_wheel_link | -70.0, 96.0, 32.5 | -0.0700, 0.0960, 0.0000 | parallel to base_link |
| rear_right_wheel_link | -70.0, -96.0, 32.5 | -0.0700, -0.0960, 0.0000 | parallel to base_link |
| lidar_link | 0.0, 0.0, 201.0 | 0.0000, 0.0000, 0.1685 | CAD component parallel to base_link; URDF frame yawed by pi (assumption) |
| camera_tilt_link | 80.0, 0.0, 157.5 | 0.0800, 0.0000, 0.1250 | parallel to base_link |
| camera_link | 100.5, 0.0, 157.5 | 0.1005, 0.0000, 0.1250 | parallel to base_link |
| camera_optical_frame | 100.5, 0.0, 157.5 | 0.1005, 0.0000, 0.1250 | x = -Y, y = -Z, z = +X of base_link |
| imu_link | -100.0, 58.0, 133.8 | -0.1000, 0.0580, 0.1013 | parallel to base_link |

## Frame definitions

* Wheel links: origin on the wheel axis in the wheel centre plane. All four are parallel to `base_link`,
  so a positive joint velocity drives forward on every wheel.
* `lidar_link`: on the A1M8 rotation axis at the height of the scan plane (201.0 mm above the ground).
* `camera_tilt_link`: on the tilt axis, mid-way between the cheeks.
* `camera_link`: centre of the front face of the webcam placeholder, +X out of the lens.
* `camera_optical_frame`: same origin, z forward, x right, y down (rpy -pi/2, 0, -pi/2 from `camera_link`).
* `imu_link`: centre of the magnetometer module.

## How the frames were checked

The URDF is expanded and its forward kinematics compared with the origins of the Fusion components:
see `docs/validation_report.md`.
