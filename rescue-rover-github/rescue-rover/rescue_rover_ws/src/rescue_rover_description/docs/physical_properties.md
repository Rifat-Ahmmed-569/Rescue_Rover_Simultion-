# Physical properties

**Nothing has been weighed.** Total mass 2.598 kg, of which 195 g comes from manufacturer figures,
1416 g from estimates and 987 g from placeholders for components that are not identified yet.

| Tier | Meaning |
|---|---|
| datasheet | manufacturer figure, not weighed: RPLIDAR A1M8 170 g, MG90S 13.4 g, 608ZZ 12 g |
| estimate | computed or typical: printed parts, fasteners, Raspberry Pi 5, small electronics |
| placeholder | the component is not identified: gearmotors, LiPo, power bank, webcam, buck converter, wiring |

## How the numbers are made

* Printed parts: 1.2 mm solid skin over the whole surface plus 20 % infill, PETG 1.27 g/cm3, TPU 1.21 g/cm3.
  This is a stand-in for slicer output. Replace it when the parts are sliced.
* Fasteners: modelled volume times density (steel 7.85, brass 8.5, nylon 1.15 g/cm3). Threads and sockets are
  not modelled, so screws come out slightly heavy.
* Inertia: the tensor Fusion 360 reports for each body, scaled by (mass used here / Fusion mass), summed per
  link and moved to the link centre of mass. It therefore assumes each body is uniformly dense.
* Values in `config/physical_properties.yaml` are rounded to 0.1 g, 0.1 mm and 3 to 4 significant digits.

## Per link

| Link | Mass kg | Centre of mass in link frame, mm | Ixx | Iyy | Izz | Made up of |
|---|---|---|---|---|---|---|
| base_link | 2.0936 | -1.6, 0.7, 42.4 | 0.006203 | 0.00942 | 0.01186 | datasheet 25 g, estimate 1183 g, placeholder 885 g |
| front_left_wheel_link | 0.0427 | 0.0, 0.0, 0.1 | 1.347e-05 | 2.184e-05 | 1.345e-05 | estimate 42 g, placeholder 0 g |
| front_right_wheel_link | 0.0427 | -0.0, -0.0, 0.1 | 1.347e-05 | 2.184e-05 | 1.345e-05 | estimate 42 g, placeholder 0 g |
| rear_left_wheel_link | 0.0427 | 0.0, 0.0, 0.1 | 1.347e-05 | 2.184e-05 | 1.345e-05 | estimate 42 g, placeholder 0 g |
| rear_right_wheel_link | 0.0427 | -0.0, -0.0, 0.1 | 1.347e-05 | 2.184e-05 | 1.345e-05 | estimate 42 g, placeholder 0 g |
| lidar_link | 0.1723 | -11.9, 0.4, -15.2 | 7.264e-05 | 0.0001436 | 0.0001621 | datasheet 170 g, estimate 2 g |
| camera_tilt_link | 0.0579 | -5.2, -9.5, -4.2 | 0.0001228 | 1.831e-05 | 0.000122 | estimate 58 g |
| camera_link | 0.1000 | -20.4, 0.0, -0.0 | 8.185e-05 | 1.727e-05 | 8.47e-05 | placeholder 100 g |
| imu_link | 0.0038 | 0.0, 0.0, -1.6 | 7.59e-08 | 9.296e-08 | 1.213e-07 | estimate 4 g |

Inertia in kg m2 about the centre of mass, link axes. Off-diagonal terms are in the YAML file.

## Per component

| Link | Component | Bodies | Mass g | Tier | Basis |
|---|---|---|---|---|---|
| base_link | power_bank_placeholder | 1 | 400.0 | placeholder | 20 Ah USB power bank: model not identified |
| base_link | lipo_3s_placeholder | 1 | 185.0 | placeholder | 3S LiPo: pack not identified |
| lidar_link | rplidar_a1m8 | 27 | 170.0 | datasheet | SLAMTEC RPLIDAR A1M8 datasheet (LD108) |
| base_link | gearmotor_16ga_placeholder | 12 | 140.0 | placeholder | 16GA gearmotor not identified |
| base_link | base_plate | 1 | 137.0 | estimate | PETG print: skin + 20 % infill model |
| base_link | top_deck | 1 | 114.1 | estimate | PETG print: skin + 20 % infill model |
| base_link | electronics_tray | 1 | 108.6 | estimate | PETG print: skin + 20 % infill model |
| camera_link | webcam_placeholder | 2 | 100.0 | placeholder | webcam: model not confirmed |
| base_link | wiring_allowance | 1 | 100.0 | placeholder | wiring harness allowance lumped at (0, 0, 80) mm |
| base_link | fasteners_base_link | 98 | 82.5 | estimate | steel fastener: modelled volume x 7.85 g/cm3 |
| base_link | battery_cassette_base | 1 | 73.8 | estimate | PETG print: skin + 20 % infill model |
| base_link | electronics_placeholders | 1 | 60.0 | placeholder | 10 A buck module: not identified |
| base_link | motor_bracket | 4 | 54.5 | estimate | PETG print: skin + 20 % infill model |
| base_link | vero_board_160x100 | 1 | 47.4 | estimate | prototyping board blank: volume x 1.85 g/cm3 |
| base_link | raspberry_pi_5 | 89 | 46.0 | estimate | Raspberry Pi 5 board: commonly quoted mass, no official figure, not weighed |
| base_link | lidar_riser | 1 | 45.3 | estimate | PETG print: skin + 20 % infill model |
| camera_tilt_link | camera_cradle | 2 | 45.0 | estimate | PETG print: skin + 20 % infill model |
| base_link | power_bank_sled | 1 | 38.0 | estimate | PETG print: skin + 20 % infill model |
| base_link | side_shear_panel | 2 | 37.9 | estimate | PETG print: skin + 20 % infill model |
| base_link | control_panel | 1 | 36.0 | estimate | PETG print: skin + 20 % infill model |
| base_link | electronics_placeholders | 1 | 35.0 | estimate | 22 mm short-body E-stop |
| base_link | rear_bumper | 1 | 30.6 | estimate | PETG print: skin + 20 % infill model |
| base_link | front_bumper | 1 | 29.2 | estimate | PETG print: skin + 20 % infill model |
| base_link | deck_post | 4 | 23.0 | estimate | PETG print: skin + 20 % infill model |
| front_left_wheel_link | wheel_rim | 1 | 22.0 | estimate | PETG print: skin + 20 % infill model |
| front_right_wheel_link | wheel_rim | 1 | 22.0 | estimate | PETG print: skin + 20 % infill model |
| rear_left_wheel_link | wheel_rim | 1 | 22.0 | estimate | PETG print: skin + 20 % infill model |
| rear_right_wheel_link | wheel_rim | 1 | 22.0 | estimate | PETG print: skin + 20 % infill model |
| base_link | lipo_sled | 1 | 21.0 | estimate | PETG print: skin + 20 % infill model |
| base_link | wheel_fender_a | 2 | 20.8 | estimate | PETG print: skin + 20 % infill model |
| base_link | wheel_fender_b | 2 | 20.8 | estimate | PETG print: skin + 20 % infill model |
| base_link | pi_active_cooler | 1 | 20.0 | estimate | Raspberry Pi Active Cooler: assumed, not weighed |
| front_left_wheel_link | tpu_tire | 1 | 19.4 | estimate | TPU print: skin + 20 % infill model |
| front_right_wheel_link | tpu_tire | 1 | 19.4 | estimate | TPU print: skin + 20 % infill model |
| rear_left_wheel_link | tpu_tire | 1 | 19.4 | estimate | TPU print: skin + 20 % infill model |
| rear_right_wheel_link | tpu_tire | 1 | 19.4 | estimate | TPU print: skin + 20 % infill model |
| base_link | fasteners_base_link | 80 | 17.7 | estimate | brass insert: modelled volume x 8.5 g/cm3 |
| base_link | pi_carrier | 1 | 16.4 | estimate | PETG print: skin + 20 % infill model |
| base_link | pcb_standoff | 6 | 16.0 | estimate | PETG print: skin + 20 % infill model |
| base_link | mg90s_servo_tilt | 2 | 13.4 | datasheet | TowerPro MG90S datasheet |
| base_link | pi_carrier_guides | 2 | 12.6 | estimate | PETG print: skin + 20 % infill model |
| base_link | bearing_608zz | 1 | 12.0 | datasheet | 608ZZ catalogue mass (NSK lists 12.2 g) |
| base_link | electronics_placeholders | 1 | 12.0 | estimate | 16 mm selector |
| base_link | tilt_cheek_idle | 1 | 9.6 | estimate | PETG print: skin + 20 % infill model |
| camera_tilt_link | tilt_idle_axle | 1 | 8.7 | estimate | 8 mm steel pin: volume x 7.85 g/cm3 |
| base_link | electronics_placeholders | 1 | 8.0 | estimate | Black Pill with sockets |
| base_link | electronics_placeholders | 2 | 8.0 | estimate | TB6612FNG breakout with headers |
| base_link | electronics_placeholders | 1 | 8.0 | estimate | XT60 pair |
| base_link | electronics_placeholders | 1 | 8.0 | estimate | 12 mm latching switch |
| base_link | electronics_placeholders | 1 | 8.0 | estimate | 12 mm push button |
| base_link | tilt_cheek_drive | 1 | 7.2 | estimate | PETG print: skin + 20 % infill model |
| base_link | electronics_placeholders | 1 | 6.0 | estimate | blade fuse and holder |
| base_link | electronics_placeholders | 4 | 6.0 | estimate | 10 mm LED |
| base_link | power_bank_pad_and_straps | 3 | 3.7 | estimate | webbing strap |
| base_link | electronics_placeholders | 1 | 3.0 | estimate | GY-521 MPU6050 breakout |
| base_link | lipo_pad_and_straps | 3 | 2.7 | estimate | webbing strap |
| lidar_link | fasteners_lidar_link | 4 | 2.3 | estimate | steel fastener: modelled volume x 7.85 g/cm3 |
| camera_tilt_link | fasteners_camera_tilt_link | 6 | 2.2 | estimate | steel fastener: modelled volume x 7.85 g/cm3 |
| base_link | electronics_placeholders | 4 | 2.0 | estimate | 5 mm LED |
| imu_link | magnetometer_module | 1 | 2.0 | estimate | magnetometer breakout |
| base_link | power_bank_pad_and_straps | 1 | 2.0 | estimate | foam pad |
| base_link | camera_cable_anchor | 1 | 1.6 | estimate | PETG print: skin + 20 % infill model |
| base_link | vero_front_gate | 1 | 1.5 | estimate | PETG print: skin + 20 % infill model |
| imu_link | magnetometer_module | 1 | 1.4 | estimate | PETG print: skin + 20 % infill model |
| base_link | electronics_placeholders | 1 | 1.0 | estimate | 5 mm LED with bezel |
| camera_tilt_link | mg90s_horn_tilt | 1 | 1.0 | estimate | MG90S disc horn |
| base_link | lipo_pad_and_straps | 1 | 0.9 | estimate | foam pad |
| front_left_wheel_link | wheel_hub_hardware | 2 | 0.7 | estimate | steel fastener: modelled volume x 7.85 g/cm3 |
| front_right_wheel_link | wheel_hub_hardware | 2 | 0.7 | estimate | steel fastener: modelled volume x 7.85 g/cm3 |
| rear_left_wheel_link | wheel_hub_hardware | 2 | 0.7 | estimate | steel fastener: modelled volume x 7.85 g/cm3 |
| rear_right_wheel_link | wheel_hub_hardware | 2 | 0.7 | estimate | steel fastener: modelled volume x 7.85 g/cm3 |
| camera_tilt_link | tilt_idle_axle | 2 | 0.6 | estimate | PETG print: skin + 20 % infill model |
| camera_tilt_link | fasteners_camera_tilt_link | 2 | 0.5 | estimate | brass insert: modelled volume x 8.5 g/cm3 |
| front_left_wheel_link | motor_shaft_placeholder | 1 | 0.5 | placeholder | gearmotor shaft: motor not identified |
| front_right_wheel_link | motor_shaft_placeholder | 1 | 0.5 | placeholder | gearmotor shaft: motor not identified |
| rear_left_wheel_link | motor_shaft_placeholder | 1 | 0.5 | placeholder | gearmotor shaft: motor not identified |
| rear_right_wheel_link | motor_shaft_placeholder | 1 | 0.5 | placeholder | gearmotor shaft: motor not identified |
| imu_link | fasteners_imu_link | 2 | 0.3 | estimate | nylon screw: modelled volume x 1.15 g/cm3 |

The same table per body is in `docs/mass_breakdown.csv`.

## Contact and joint dynamics

* Tyre friction: not measured. `wheel_mu1` and `wheel_mu2` default to 1.0, the Gazebo default.
* Joint damping and friction: not measured, not set.
* Wheel torque and speed limits: not set, the gearmotor is not identified.
