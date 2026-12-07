# Mesh inventory

All meshes are binary STL, in metres, in the frame of their link. They are generated from the Fusion
tessellation of the approved assembly (chord tolerance 0.08 mm); they are not the manufacturing STL files.

## Visual meshes: 31 files, 161694 triangles

One file per link and colour. Inserts and nuts (hidden inside the parts) are left out.

| File | Link | Material | Triangles | Bodies | Size mm |
|---|---|---|---|---|---|
| meshes/visual/base_link__graphite.stl | base_link | graphite | 9404 | 12 | 221.0 x 164.0 x 151.0 |
| meshes/visual/base_link__matte_black.stl | base_link | matte_black | 4376 | 10 | 252.0 x 218.0 x 112.0 |
| meshes/visual/base_link__panel_blue.stl | base_link | panel_blue | 3936 | 10 | 191.0 x 170.0 x 76.0 |
| meshes/visual/base_link__pcb_green.stl | base_link | pcb_green | 496 | 2 | 180.0 x 108.0 x 8.3 |
| meshes/visual/base_link__rubber_black.stl | base_link | rubber_black | 216 | 8 | 161.9 x 119.0 x 33.9 |
| meshes/visual/base_link__servo_blue.stl | base_link | servo_blue | 306 | 2 | 12.2 x 32.0 x 32.5 |
| meshes/visual/base_link__signal_red.stl | base_link | signal_red | 632 | 5 | 77.5 x 82.4 x 77.6 |
| meshes/visual/base_link__silver.stl | base_link | silver | 43680 | 79 | 212.9 x 159.8 x 72.0 |
| meshes/visual/base_link__steel.stl | base_link | steel | 24078 | 133 | 218.2 x 171.0 x 145.0 |
| meshes/visual/base_link__white.stl | base_link | white | 136 | 2 | 11.0 x 37.8 x 10.0 |
| meshes/visual/front_left_wheel_link__rubber_black.stl | front_left_wheel_link | rubber_black | 1480 | 1 | 65.0 x 22.0 x 65.0 |
| meshes/visual/front_left_wheel_link__silver.stl | front_left_wheel_link | silver | 1472 | 1 | 51.0 x 29.5 x 51.0 |
| meshes/visual/front_left_wheel_link__steel.stl | front_left_wheel_link | steel | 68 | 2 | 3.0 x 10.0 x 10.5 |
| meshes/visual/front_right_wheel_link__rubber_black.stl | front_right_wheel_link | rubber_black | 1480 | 1 | 65.0 x 22.0 x 65.0 |
| meshes/visual/front_right_wheel_link__silver.stl | front_right_wheel_link | silver | 1472 | 1 | 51.0 x 29.5 x 51.0 |
| meshes/visual/front_right_wheel_link__steel.stl | front_right_wheel_link | steel | 68 | 2 | 3.0 x 10.0 x 10.5 |
| meshes/visual/rear_left_wheel_link__rubber_black.stl | rear_left_wheel_link | rubber_black | 1480 | 1 | 65.0 x 22.0 x 65.0 |
| meshes/visual/rear_left_wheel_link__silver.stl | rear_left_wheel_link | silver | 1472 | 1 | 51.0 x 29.5 x 51.0 |
| meshes/visual/rear_left_wheel_link__steel.stl | rear_left_wheel_link | steel | 68 | 2 | 3.0 x 10.0 x 10.5 |
| meshes/visual/rear_right_wheel_link__rubber_black.stl | rear_right_wheel_link | rubber_black | 1480 | 1 | 65.0 x 22.0 x 65.0 |
| meshes/visual/rear_right_wheel_link__silver.stl | rear_right_wheel_link | silver | 1472 | 1 | 51.0 x 29.5 x 51.0 |
| meshes/visual/rear_right_wheel_link__steel.stl | rear_right_wheel_link | steel | 68 | 2 | 3.0 x 10.0 x 10.5 |
| meshes/visual/lidar_link__matte_black.stl | lidar_link | matte_black | 58334 | 22 | 97.2 x 71.4 x 51.0 |
| meshes/visual/lidar_link__pcb_green.stl | lidar_link | pcb_green | 400 | 1 | 46.0 x 57.0 x 8.5 |
| meshes/visual/lidar_link__silver.stl | lidar_link | silver | 224 | 4 | 75.8 x 61.0 x 25.0 |
| meshes/visual/lidar_link__steel.stl | lidar_link | steel | 320 | 4 | 74.5 x 60.5 x 11.7 |
| meshes/visual/camera_tilt_link__steel.stl | camera_tilt_link | steel | 796 | 9 | 33.9 x 136.8 x 28.4 |
| meshes/visual/camera_tilt_link__white.stl | camera_tilt_link | white | 1696 | 3 | 47.5 x 120.5 x 40.8 |
| meshes/visual/camera_link__matte_black.stl | camera_link | matte_black | 184 | 2 | 38.0 x 95.0 x 30.0 |
| meshes/visual/imu_link__pcb_green.stl | imu_link | pcb_green | 216 | 2 | 16.0 x 14.0 x 7.6 |
| meshes/visual/imu_link__white.stl | imu_link | white | 184 | 2 | 13.5 x 5.4 x 15.0 |

## Collision meshes: 18 files, 1576 triangles

Each file is one convex hull of real parts. The four wheels use cylinder primitives instead (radius 0.0325 m,
length 0.022 m), because a faceted wheel does not roll smoothly.

| File | Link | Covers | Triangles | Closed |
|---|---|---|---|---|
| meshes/collision/base_link__chassis_plate.stl | base_link | base plate | 124 | yes |
| meshes/collision/base_link__front_bumper.stl | base_link | front bumper and headlights | 32 | yes |
| meshes/collision/base_link__rear_bumper.stl | base_link | rear bumper and tail lights | 28 | yes |
| meshes/collision/base_link__motor_mount_front_left.stl | base_link | motor bracket with its gearmotor | 72 | yes |
| meshes/collision/base_link__motor_mount_front_right.stl | base_link | motor bracket with its gearmotor | 72 | yes |
| meshes/collision/base_link__motor_mount_rear_left.stl | base_link | motor bracket with its gearmotor | 72 | yes |
| meshes/collision/base_link__motor_mount_rear_right.stl | base_link | motor bracket with its gearmotor | 72 | yes |
| meshes/collision/base_link__electronics_bay.stl | base_link | batteries, tray, electronics, posts and rear panel between plate and deck | 222 | yes |
| meshes/collision/base_link__estop_actuator.stl | base_link | E-stop, the part that protrudes behind the rear bumper | 182 | yes |
| meshes/collision/base_link__side_panel_left.stl | base_link | side shear panel and marker lights | 50 | yes |
| meshes/collision/base_link__side_panel_right.stl | base_link | side shear panel and marker lights | 50 | yes |
| meshes/collision/base_link__top_deck.stl | base_link | upper deck | 124 | yes |
| meshes/collision/base_link__lidar_riser.stl | base_link | LiDAR riser | 60 | yes |
| meshes/collision/base_link__tilt_servo.stl | base_link | tilt servo body | 72 | yes |
| meshes/collision/base_link__tilt_cheek_drive.stl | base_link | drive cheek plate (foot left out) | 16 | yes |
| meshes/collision/base_link__tilt_cheek_idle.stl | base_link | idle cheek block with the bearing (foot left out) | 20 | yes |
| meshes/collision/lidar_link__a1m8.stl | lidar_link | RPLIDAR A1M8 with its standoffs | 186 | yes |
| meshes/collision/camera_tilt_link__camera_head.stl | camera_tilt_link | cradle, top clamp and webcam (moves with the tilt joint) | 122 | yes |

Left out of the collision model on purpose: the wheel fenders (a convex shape around an arch would overlap
the wheel), the cheek feet, the servo horn and axle parts between the cheeks and the cradle, and the magnetometer.
`camera_link` has no collision of its own: the webcam is inside the `camera_head` shape on `camera_tilt_link`.
