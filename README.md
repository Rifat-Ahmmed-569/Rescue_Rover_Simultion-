# Rescue Rover

A simulation-first ROS 2 project for a small four-wheel rescue rover. This repository includes the rover's URDF/Xacro model and STL meshes, a Gazebo city world, a 2D LiDAR, camera/contour vision, manual controls, and a cautious autonomous right-hand maze solver.

<img width="2000" height="820" alt="image" src="https://github.com/user-attachments/assets/02b004de-9d59-4c8a-893a-e3c165237ed5" />


## What's included

- `rescue_rover_ws/src/rescue_rover_description/` — URDF/Xacro, visual and collision STL meshes, controller/sensor configuration, RViz setup, and Gazebo worlds (`city.sdf`, `walled.sdf`, and `empty.sdf`).
- `rescue_rover_ws/src/rescue_rover_vision/` — OpenCV contour processing from the camera feed.
- `rescue_rover_ws/src/rescue_rover_dashboard/` — camera dashboard, manual drive controls, emergency stop, and autonomous maze-solve button.
- `hardware/bot_circuit_diagram.jpg` — supplied rover circuit diagram.
- `docs/` within the description package — frame, sensor, mesh, mass, and assumptions notes.

The included 3D assets are STL exports referenced by the URDF/Xacro. Native CAD assembly files (for example STEP or Fusion 360 files) were not present in the supplied project.

## Requirements

Use one ROS 2 distribution consistently in every terminal. The model documentation targets ROS 2 Jazzy with Gazebo Harmonic. This workspace was also built and run locally with ROS 2 Humble and the installed ROS-Gazebo/control packages. Package availability can differ by ROS distribution.

Install ROS 2, `colcon`, `rosdep`, and the matching Gazebo/ROS integration packages for your ROS distribution. Then from the repository root:

```bash
sudo apt update
sudo apt install python3-colcon-common-extensions python3-rosdep
sudo rosdep init   # run once per computer; skip if already initialized
rosdep update
source /opt/ros/jazzy/setup.bash   # use humble here if that is your installed distro
cd rescue_rover_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

If `rosdep init` says it has already been initialized, continue with `rosdep update`. Open a fresh terminal and repeat the two `source` commands before running ROS commands:

```bash
source /opt/ros/jazzy/setup.bash
source /path/to/rescue-rover/rescue_rover_ws/install/setup.bash
```

## Run the full simulation

Run these commands in separate terminals, sourcing ROS and the workspace overlay in each one.

**Terminal 1 — Gazebo city and rover:**

```bash
ros2 launch rescue_rover_description gazebo.launch.py
```

The city is the default world. To use the enclosed practice maze instead:

```bash
ros2 launch rescue_rover_description gazebo.launch.py \
  world:="$(ros2 pkg prefix rescue_rover_description)/share/rescue_rover_description/worlds/walled.sdf"
```

**Terminal 2 — OpenCV camera processing:**

```bash
ros2 launch rescue_rover_vision vision.launch.py
```

**Terminal 3 — Dashboard:**

```bash
ros2 launch rescue_rover_dashboard dashboard.launch.py
```

Open [http://localhost:8000](http://localhost:8000). The dashboard shows the raw and processed camera feeds, detection status, manual controls, an emergency stop, and **Start Autonomous Solve**. The autonomous mode waits for three valid 360-degree LiDAR scans, then follows local openings using a right-hand rule and odometry. It is capped at 0.12 m/s. Stale LiDAR stops its motion; manual input cancels autonomous mode. The emergency stop is available at all times.

**Optional Terminal 4 — RViz with the live LiDAR scan:**

```bash
rviz2 -d src/rescue_rover_description/rviz/rescue_rover.rviz
```

## Check that the sensors and controllers are live

```bash
ros2 topic hz /scan
ros2 topic echo /joint_states --once
ros2 topic echo /diff_drive_controller/odom --once
ros2 control list_controllers
```

Expected topics include `/scan`, `/joint_states`, `/dynamic_joint_states`, `/diff_drive_controller/odom`, `/camera/image_raw`, and `/camera/image_processed`.

## How to continue

1. **Check the model against the real rover.** Update the documented assumptions with measured dimensions, masses, camera field of view, LiDAR orientation, and motor/encoder specifications. Do not treat provisional values as measured hardware data.
2. **Build a real SLAM map.** Add and configure `slam_toolbox` for `/scan`, `/diff_drive_controller/odom`, `odom`, and `base_footprint`; record a repeatable city route, save the map, and inspect loop closure and drift.
3. **Add map-based navigation.** Once the map and odometry are reliable, connect Nav2 or a grid planner and test route completion, recovery, and emergency-stop behavior in simulation.
4. **Create a useful vision dataset.** Record camera images from varied lighting and viewpoints, label the objects you want to recognize, split training and validation data, and measure results. The included OpenCV node currently detects image contours; it is not a trained object detector.
5. **Validate before hardware use.** Confirm motor limits and wiring, test the emergency stop, and keep autonomous commands simulation-only until the physical rover has been separately integrated and safety-checked.

The current right-hand solver is reactive: it uses local LiDAR openings and odometry, and does not build a global SLAM map or report that every city block has been solved.

## Put this project on GitHub

The ZIP archive is a convenient way to move the project, but GitHub's repository upload page does not unpack a ZIP into source files. Extract the archive first, then:

1. Create a new empty repository on GitHub.
2. On the repository page, choose **Add file → Upload files**.
3. Drag the extracted project files/folders into the page and commit them. GitHub's browser uploader accepts at most 100 files per upload and 25 MiB per file, so upload the project in a few batches if needed. For a one-step import, use GitHub Desktop or the command line instead.

Command-line alternative, from the extracted repository directory:

```bash
git init -b main
git add .
git commit -m "Add rescue rover simulation"
git remote add origin https://github.com/YOUR-USER/YOUR-REPOSITORY.git
git push -u origin main
```

Before making the repository public, choose a project license and check redistribution terms for third-party assets. The ROS package manifests still contain placeholder license/maintainer metadata, and the LiDAR mesh documentation calls out an asset whose vendor terms should be checked.
