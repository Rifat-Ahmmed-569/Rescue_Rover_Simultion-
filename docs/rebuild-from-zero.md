# Rebuild the Rescue Rover from Fundamentals

This is a staged curriculum. Do not start with the dashboard or autonomy. Build one layer, test it, and only then continue.

## Development rules
- Keep the original repository as a reference implementation.
- Use a separate workspace or branch for your independent rebuild.
- Write each file yourself; use the reference to understand the design.
- Do not copy numeric values without recording their source.
- After every milestone, record expected inputs, outputs, and test evidence.
- Keep simulation code separate from future MCU/hardware code.

## 0. Prepare the environment
Learn Linux terminal basics, environment sourcing, ROS 2 workspaces, colcon, rosdep, package manifests, and ament build types.

```bash
mkdir -p ~/rescue_rover_learning_ws/src
cd ~/rescue_rover_learning_ws
```

Create one minimal ament_cmake package and one minimal ament_python package. Build them with colcon.

## 1. Minimal URDF
Create only base_footprint, base_link, a fixed joint, and primitive box visual/collision geometry. Learn XML, URDF, links, joints, parent/child relationships, xyz/rpy, and frames.

Test with `check_urdf robot.urdf`, then launch robot_state_publisher and inspect TF. Exercise: add four wheel links as cylinders.

## 2. CAD-to-robot geometry
Decide which parts move relative to the chassis, which can be grouped into one link, where each link frame belongs, and how collision geometry should be simplified. Learn transforms, mesh tessellation, convex collision geometry, unit conversion, and package mesh URIs.

Exercise: replace one wheel's visual primitive with an STL mesh while retaining a cylinder collision shape.

## 3. Joints and YAML configuration
Move wheel radius/width/track, joint xyz/rpy, axes, and camera tilt limits into YAML. Use Xacro macros for repeated wheel definitions. Learn YAML maps/lists, Xacro properties/arguments/macros, conditional expansion, continuous vs revolute joints.

Exercise: change wheel radius in YAML and verify generated URDF and controller values agree.

## 4. Mass and inertia
Add mass, centre of mass, and inertia for every physical link. Learn kg, metres, kg·m², inertia tensors, positive definiteness, and why visual geometry does not determine dynamics. Exercise: calculate a box's inertia and compare it with the model.

## 5. Gazebo spawn
Start in an empty world. Learn SDF worlds, physics systems, gravity, contact, collision geometry, sensor plugins, and spawn flow. Verify the rover settles on its wheels before adding a city world.

## 6. ros2_control
Control one wheel, then four wheels, then the camera tilt joint. Learn hardware interfaces, command vs state interfaces, controller_manager, joint_state_broadcaster, diff_drive_controller, TwistStamped. Test controller activation, wheel state changes, forward/reverse, rotation, and tilt limits.

## 7. Sensors and bridges
Enable LiDAR, then camera, then IMU. Learn LaserScan fields, Image encoding, IMU fields, bridge message mappings, sensor update rate, and QoS. Test with `ros2 topic hz /scan`, `ros2 topic echo /scan --once`, and equivalent camera/IMU checks.

## 8. OpenCV ROS node
Start by subscribing to an image and printing dimensions. Then add CvBridge, grayscale, Gaussian blur, Canny, contour extraction, area filtering, rectangles, processed-image publisher, and status publisher. Learn ROS nodes, publishers, subscriptions, callbacks, parameters, and pixel arrays.

Exercise: vary Canny thresholds and minimum area from the launch file.

## 9. Dashboard
Build a static HTTP page first. Add a JSON status route, ROS image subscriber, JPEG encoding, MJPEG stream, command POST route, browser controls, dead-man timeout, and emergency-stop latch. Learn HTTP GET/POST, JSON, threading, locks, browser fetch, pointer/keyboard events, and multipart streams.

Exercise: stop refreshing manual commands and verify the ROS watchdog publishes zero.

## 10. Reactive navigation
Subscribe to LaserScan and print front/left/right sectors. Add odometry, quaternion-to-yaw conversion, blocked-front detection, turning, junction state, right-hand preference, stale-sensor watchdog, and manual override. Learn angle wrapping, sector statistics, state machines, thresholds, odometry drift, and watchdogs.

Test in the walled world first. Change one threshold at a time and log the result.

## Acceptance checklist
- [ ] Robot description parses.
- [ ] TF frames have expected relationships.
- [ ] Visual and collision geometry both load.
- [ ] Robot spawns and settles in an empty world.
- [ ] Each wheel joint responds correctly.
- [ ] Camera tilt reaches both configured limits.
- [ ] LiDAR, camera, and IMU messages arrive.
- [ ] Vision node publishes processed images and status.
- [ ] Dashboard streams update with ROS data.
- [ ] Manual commands stop after dead-man timeout.
- [ ] Emergency stop blocks manual and autonomous commands.
- [ ] Autonomy stops when LiDAR becomes stale.
- [ ] Navigation behaviour is tested in the walled world.

## Suggested independent workspace

```text
rescue_rover_learning_ws/
└── src/
    ├── rover_description/
    │   ├── urdf/ meshes/ config/ launch/ rviz/ worlds/
    ├── rover_vision/
    │   ├── launch/ rover_vision/
    └── rover_dashboard/
        ├── launch/ templates/ rover_dashboard/
```

## Future milestones (not implemented here)
Encoder-based closed-loop odometry; STM32 motor firmware; UART/CAN/micro-ROS; physical emergency-stop circuit; SLAM Toolbox; Nav2/global planner; labelled vision dataset and trained detector; hardware-in-the-loop testing.
