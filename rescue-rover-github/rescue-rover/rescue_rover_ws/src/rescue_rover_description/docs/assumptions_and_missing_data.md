# Assumptions and missing measurements

Everything below is either assumed or not known. None of it could be taken from the Fusion 360 assembly.

## Must be supplied before the simulation can be called representative

| Item | State now | Where to put the real value |
|---|---|---|
| Gearmotor stall torque and no-load speed | not set: wheel joints have no effort or velocity limit, so the simulated motors are as strong as the controller asks | `effort_limit`, `velocity_limit` of the wheel joints in `config/joints.yaml`; speed limits in `config/controllers.yaml` |
| Camera field of view and resolution | not set: the simulated camera is not created | `config/sensors.yaml`, or `camera_hfov`, `camera_width`, `camera_height` launch arguments |
| A1M8 zero-degree direction | assumed on the motor-pod side, frame yawed by pi | yaw of `lidar_joint` in `config/joints.yaml` |
| Weighed masses | none; see `docs/physical_properties.md` | `config/physical_properties.yaml` (regenerate from CAD after changing the mass model) |
| Tyre friction on the real floor | Gazebo default 1.0 | `wheel_mu1`, `wheel_mu2` launch arguments |

## Placeholders carried over from the CAD

| Item | Value in the model |
|---|---|
| Webcam | block 35 x 95 x 30 mm, 100 g, lens at the centre of the front face. The first brief names a FIFINE K420, whose maker publishes about 75 x 53 x 49 mm and 61 g: that does not match the block, so the camera head geometry and mass are provisional |
| Gearmotor | gearbox dia 16 x 13 mm, can dia 16 x 24.5 mm, encoder envelope dia 18 x 10 mm, 35 g, shaft dia 3 x 10 mm |
| 3S LiPo | 120 x 36 x 28 mm, 185 g |
| Power bank | 146 x 68 x 25 mm, 400 g |
| Buck converter | 60 x 51 x 22 mm, 60 g |
| Wiring | 100 g lumped at (0, 0, 80) mm above the ground point |

## Other assumptions

* IMU: the device model is not confirmed, its axes are assumed parallel to the chassis, no noise model is set.
* LiDAR noise: 0.01 m standard deviation is a working value; the datasheet gives accuracy as a percentage of range.
* Joint damping and friction: none measured, none set.
* Skid steer: `wheel_separation` is the CAD track (0.192 m). A four-wheel skid-steer base turns less than a
  two-wheel model predicts; tune `wheel_separation_multiplier` against a measured 360 degree turn.
* The wheel collision is a cylinder of the tyre's outer size; the chevron tread is visual only.
* Printed-part masses use a skin plus 20 % infill model, not slicer output.

## Not in the assembly

No camera pan joint, no robotic arm, no gripper, no wheel encoders as separate parts. The model does not invent them.

## Not tested

The package was generated and checked on a Windows PC without ROS 2 or Gazebo. `check_urdf`, RViz and Gazebo
have not been run. See `docs/validation_report.md` for what was checked and what was not.
