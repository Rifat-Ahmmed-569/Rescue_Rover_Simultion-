# Rescue Rover Engineering Textbook

This textbook is designed to help you understand the repository and then rebuild it independently.

## Study order

1. [System architecture](architecture.md) — data flow between Gazebo, ROS 2, Python, and the browser.
2. [Source-code walkthrough](source-code-walkthrough.md) — Xacro, YAML, launch files, ROS 2 nodes, OpenCV, HTTP, and navigation.
3. [Rebuild from zero](rebuild-from-zero.md) — staged implementation curriculum.
4. [Audit findings and limitations](known-limitations.md) — verified implementation, stale reports, and unresolved risks.

## Source map

### Robot description
- `rescue_rover_description/urdf/rescue_rover.xacro`: top-level robot description.
- `rescue_rover_geometry.xacro`: generated visual/collision mesh declarations.
- `rescue_rover.ros2_control.xacro`: simulated hardware interfaces.
- `rescue_rover.gazebo.xacro`: Gazebo contact and sensor definitions.
- `config/joints.yaml`: joint transforms, axes, dimensions, and limits.
- `config/physical_properties.yaml`: mass, centre of mass, and inertia.
- `config/sensors.yaml`: sensor settings and confidence labels.
- `config/controllers.yaml`: controller manager and controller parameters.
- `config/gz_bridge.yaml`: Gazebo-to-ROS message bridge.

### ROS 2 applications
- `rescue_rover_vision/rescue_rover_vision/contour_processor.py`: OpenCV image node.
- `rescue_rover_dashboard/rescue_rover_dashboard/dashboard_node.py`: ROS subscriptions, navigation, watchdog, command publisher.
- `dashboard_server.py`: HTTP routes, MJPEG streams, and browser commands.
- `templates/index.html`: browser UI and JavaScript controls.

## Evidence labels
- **CAD-derived:** measured/exported from the named CAD assembly.
- **Datasheet:** manufacturer specification.
- **Specified:** supplied by the project brief.
- **Estimate:** calculated or approximated, not measured.
- **Placeholder:** real component not yet identified.
- **Assumption:** plausible but not verified on hardware.
- **Provisional:** working simulation value, not confirmed physical specification.
- **Not runtime-verified:** static inspection only; no live ROS/Gazebo test has confirmed it.

## Study method
For every source file, identify its responsibility, inputs, outputs, dependencies, and execution path. Change one parameter at a time, rebuild, observe the effect, and explain it in your own words. Do not simply memorise generated code.

## Learning sequence
Render in RViz → spawn in empty Gazebo → test joints → bridge sensors → process camera → publish manual commands → connect dashboard → implement reactive navigation. If one layer fails, debug it before adding the next.
