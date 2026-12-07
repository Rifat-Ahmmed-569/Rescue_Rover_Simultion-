# Sensor mounting

Positions are measured in the approved Fusion assembly. Sensor behaviour (rates, ranges, noise) is in
`config/sensors.yaml` and reaches Gazebo only through `urdf/rescue_rover.gazebo.xacro`.

## 2D LiDAR: SLAMTEC RPLIDAR A1M8

* Frame `lidar_link`: (0.0000, 0.0000, 0.1685) m in `base_link`, which is 201.0 mm above the ground.
* On the chassis centre line and centre (x = 0, y = 0), on a 28 mm printed riser on the deck.
* The sensor body is mounted with its motor pod towards the rear (-X).
* Highest robot part under the scan plane: the camera head, 190.35 mm at a tilt of +52.5 deg, 10.65 mm below
  the plane. Highest fixed part: the tilt cheeks at 172.5 mm.
* **Assumption:** the frame is yawed by pi so that +X of `lidar_link` is the sensor's zero-degree direction,
  taken to be on the motor-pod side. Check on hardware: put an object in front of the rover; if it shows up
  behind in `/scan`, set the yaw of `lidar_joint` in `config/joints.yaml` to 0 or launch with `lidar_yaw:=0.0`.

## Camera

* Tilt axis `camera_tilt_link`: (0.0800, 0.0000, 0.1250) m in `base_link`, 157.5 mm above the ground.
* Lens centre `camera_link`: 20.5 mm ahead of the tilt axis; at tilt 0 it is (0.1005, 0.0000, 0.1250) m in
  `base_link`, 157.5 mm above the ground, looking along +X.
* Tilt range -30 deg (up) to +60 deg (down).
* `camera_optical_frame` follows the ROS optical convention.
* **Not known:** camera model, field of view, resolution, lens position on the real body. The CAD carries a
  35 x 95 x 30 mm placeholder block. The simulated camera is therefore switched off until the field of view
  and resolution are supplied (see `config/sensors.yaml`).

## IMU / magnetometer

* Frame `imu_link`: (-0.1000, 0.0580, 0.1013) m in `base_link`, 133.8 mm above the ground, on the rear-left
  corner of the deck. The CAD part at this position is the magnetometer module.
* Distances from the module, measured in CAD: 167 mm to the tilt servo, 62 mm to the LiDAR motor, 95 mm to the
  nearest drive motor.
* The GY-521 (MPU6050) block sits on the prototyping board at (-0.0035, -0.0140, 0.0663) m in `base_link`.
  The link tree puts `imu_link` at the magnetometer; add a second frame if the MPU6050 data is used.
* **Assumption:** the module axes are parallel to the chassis axes.

## Not installed

Wheel encoders (only an optional envelope on each gearmotor), bumper switches, depth camera, GPS: none of
these is in the assembly, so none is configured.
