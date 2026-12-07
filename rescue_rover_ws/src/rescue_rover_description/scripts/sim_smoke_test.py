#!/usr/bin/env python3
"""
Simulation acceptance test for rescue_rover_description (run it while gazebo.launch.py is up):

    ros2 launch rescue_rover_description gazebo.launch.py world:=empty
    ros2 run rescue_rover_description sim_smoke_test.py

Checks
  1. settle      : the rover rests on its wheels without jitter (IMU rates and vertical acceleration)
  2. straight    : a 1 m straight command is followed (odometry + IMU heading)
  3. turn        : a 360 deg in-place turn completes; reports wheel-odometry yaw against IMU yaw so that
                   wheel_separation can be tuned for skid steer
  4. scan        : /scan contains no returns from the rover's own body
  5. tilt        : the camera tilt joint reaches both limits and returns to zero
Exit code 0 only if every check passes.
"""
import math
import sys
import time

import rclpy
from geometry_msgs.msg import TwistStamped
from nav_msgs.msg import Odometry
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Imu, JointState, LaserScan
from std_msgs.msg import Float64MultiArray

TILT_LOWER = -0.5236
TILT_UPPER = 1.0472


def yaw_of(q):
    return math.atan2(2.0 * (q.w * q.z + q.x * q.y), 1.0 - 2.0 * (q.y * q.y + q.z * q.z))


class SmokeTest(Node):
    def __init__(self):
        super().__init__("rescue_rover_sim_smoke_test")
        self.odom = None
        self.imu = None
        self.scan = None
        self.tilt = None
        self.imu_yaw = 0.0
        self.imu_stamp = None
        self.cmd = self.create_publisher(TwistStamped, "/diff_drive_controller/cmd_vel", 10)
        self.tilt_cmd = self.create_publisher(Float64MultiArray, "/camera_tilt_controller/commands", 10)
        self.create_subscription(Odometry, "/diff_drive_controller/odom", self.on_odom, 10)
        self.create_subscription(Imu, "/imu", self.on_imu, qos_profile_sensor_data)
        self.create_subscription(LaserScan, "/scan", self.on_scan, qos_profile_sensor_data)
        self.create_subscription(JointState, "/joint_states", self.on_joints, 10)

    def on_odom(self, msg):
        self.odom = msg

    def on_imu(self, msg):
        stamp = msg.header.stamp.sec + msg.header.stamp.nanosec * 1.0e-9
        if self.imu_stamp is not None and 0.0 < stamp - self.imu_stamp < 0.5:
            self.imu_yaw += msg.angular_velocity.z * (stamp - self.imu_stamp)
        self.imu_stamp = stamp
        self.imu = msg

    def on_scan(self, msg):
        self.scan = msg

    def on_joints(self, msg):
        if "camera_tilt_joint" in msg.name:
            self.tilt = msg.position[msg.name.index("camera_tilt_joint")]

    def spin_for(self, seconds):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            rclpy.spin_once(self, timeout_sec=0.02)

    def drive(self, linear, angular):
        msg = TwistStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "base_footprint"
        msg.twist.linear.x = linear
        msg.twist.angular.z = angular
        self.cmd.publish(msg)

    def wait_for_topics(self, timeout=30.0):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            rclpy.spin_once(self, timeout_sec=0.1)
            if None not in (self.odom, self.imu, self.scan, self.tilt):
                return True
        return False

    # ------------------------------------------------------------------ checks
    def check_settle(self):
        self.spin_for(2.0)
        rates, accel = [], []
        end = time.monotonic() + 3.0
        while time.monotonic() < end:
            rclpy.spin_once(self, timeout_sec=0.02)
            w = self.imu.angular_velocity
            rates.append(max(abs(w.x), abs(w.y), abs(w.z)))
            accel.append(self.imu.linear_acceleration.z)
        worst_rate = max(rates)
        mean_accel = sum(accel) / len(accel)
        ok = worst_rate < 0.05 and abs(mean_accel - 9.81) < 0.5
        return ok, "max |rate| {:.4f} rad/s, mean a_z {:.2f} m/s^2".format(worst_rate, mean_accel)

    def check_straight(self):
        start = self.odom.pose.pose
        x0, y0, yaw0 = start.position.x, start.position.y, yaw_of(start.orientation)
        imu0 = self.imu_yaw
        end = time.monotonic() + 15.0
        travelled = 0.0
        while time.monotonic() < end and travelled < 1.0:
            self.drive(0.2, 0.0)
            rclpy.spin_once(self, timeout_sec=0.02)
            p = self.odom.pose.pose.position
            travelled = math.hypot(p.x - x0, p.y - y0)
        self.drive(0.0, 0.0)
        self.spin_for(1.0)
        p = self.odom.pose.pose.position
        dx, dy = p.x - x0, p.y - y0
        lateral = -dx * math.sin(yaw0) + dy * math.cos(yaw0)
        drift = self.imu_yaw - imu0
        ok = travelled >= 1.0 and abs(lateral) < 0.05 and abs(drift) < 0.1
        return ok, "odom distance {:.3f} m, lateral {:.3f} m, IMU heading drift {:.3f} rad".format(
            math.hypot(dx, dy), lateral, drift)

    def check_turn(self):
        imu0 = self.imu_yaw
        last = yaw_of(self.odom.pose.pose.orientation)
        turned = 0.0
        end = time.monotonic() + 30.0
        while time.monotonic() < end and turned < 2.0 * math.pi:
            self.drive(0.0, 1.0)
            rclpy.spin_once(self, timeout_sec=0.02)
            now = yaw_of(self.odom.pose.pose.orientation)
            turned += math.atan2(math.sin(now - last), math.cos(now - last))
            last = now
        self.drive(0.0, 0.0)
        self.spin_for(1.0)
        imu_turn = self.imu_yaw - imu0
        ratio = imu_turn / turned if turned else 0.0
        ok = turned >= 2.0 * math.pi and 0.8 < ratio < 1.2
        return ok, ("odom yaw {:.2f} rad, IMU yaw {:.2f} rad, ratio {:.2f} "
                    "(set wheel_separation_multiplier to about {:.2f})").format(
                        turned, imu_turn, ratio, 1.0 / ratio if ratio else float("nan"))

    def check_scan(self):
        self.spin_for(1.0)
        finite = [r for r in self.scan.ranges if math.isfinite(r)]
        close = [r for r in finite if r < 0.30]
        return not close, "{} finite returns, {} closer than 0.30 m, range_min {:.2f} m".format(
            len(finite), len(close), self.scan.range_min)

    def check_tilt(self):
        notes = []
        ok = True
        for target in (TILT_LOWER, TILT_UPPER, 0.0):
            end = time.monotonic() + 6.0
            while time.monotonic() < end:
                self.tilt_cmd.publish(Float64MultiArray(data=[target]))
                rclpy.spin_once(self, timeout_sec=0.05)
                if abs(self.tilt - target) < 0.03:
                    break
            reached = abs(self.tilt - target) < 0.05
            ok = ok and reached
            notes.append("{:+.3f} -> {:+.3f}".format(target, self.tilt))
        return ok, ", ".join(notes)


def main():
    rclpy.init()
    node = SmokeTest()
    results = []
    if not node.wait_for_topics():
        print("FAIL  topics: /diff_drive_controller/odom, /imu, /scan or /joint_states not received")
        rclpy.shutdown()
        return 1
    for name, check in (("settle", node.check_settle), ("straight 1 m", node.check_straight),
                        ("turn 360 deg", node.check_turn), ("scan self-returns", node.check_scan),
                        ("tilt sweep", node.check_tilt)):
        ok, detail = check()
        results.append(ok)
        print("{}  {:18s} {}".format("PASS" if ok else "FAIL", name, detail))
    node.destroy_node()
    rclpy.shutdown()
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
