import os
import math
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import cv2
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from nav_msgs.msg import Odometry
from sensor_msgs.msg import Image, LaserScan
from std_msgs.msg import String
from geometry_msgs.msg import TwistStamped
from rclpy.qos import qos_profile_sensor_data


class FrameStore:
    def __init__(self):
        self._lock = threading.Lock()
        self.raw = None
        self.processed = None
        self.status = 'detected=0'
        self.raw_time = 0.0
        self.processed_time = 0.0
        self.linear = 0.0
        self.angular = 0.0
        self.deadman_time = 0.0
        self.emergency_stop = False
        self.command_status = 'Stopped'
        self.autonomous_active = False
        self.autonomous_status = 'Idle'
        self.last_scan_time = 0.0

    def set_raw(self, jpeg):
        with self._lock:
            self.raw = jpeg
            self.raw_time = time.monotonic()

    def set_processed(self, jpeg):
        with self._lock:
            self.processed = jpeg
            self.processed_time = time.monotonic()

    def set_status(self, status):
        with self._lock:
            self.status = status

    def set_command(self, linear, angular, emergency_stop=False):
        with self._lock:
            if emergency_stop:
                self.emergency_stop = True
                self.autonomous_active = False
                self.autonomous_status = 'Emergency stop'
                self.linear = 0.0
                self.angular = 0.0
                self.deadman_time = 0.0
                self.command_status = 'Emergency stopped'
                return
            if self.autonomous_active:
                self.autonomous_status = 'Cancelled by manual control'
            self.autonomous_active = False
            self.emergency_stop = False
            self.linear = float(linear)
            self.angular = float(angular)
            self.deadman_time = time.monotonic()
            self.command_status = 'Active' if abs(linear) > 0.001 or abs(angular) > 0.001 else 'Stopped'

    def clear_command(self):
        with self._lock:
            self.emergency_stop = False
            self.autonomous_active = False
            self.autonomous_status = 'Idle'
            self.linear = 0.0
            self.angular = 0.0
            self.deadman_time = 0.0
            self.command_status = 'Stopped'

    def set_autonomous(self, active):
        with self._lock:
            if active and self.emergency_stop:
                return False
            self.autonomous_active = bool(active)
            self.linear = 0.0
            self.angular = 0.0
            self.deadman_time = 0.0
            self.command_status = 'Autonomous scanning' if active else 'Autonomous stopped'
            self.autonomous_status = 'Starting LiDAR scan' if active else 'Stopped'
            return True

    def set_autonomous_command(self, linear, angular, status):
        with self._lock:
            if not self.autonomous_active or self.emergency_stop:
                return
            self.linear = float(linear)
            self.angular = float(angular)
            self.deadman_time = time.monotonic()
            self.autonomous_status = str(status)
            self.command_status = f'Autonomous: {status}'

    def mark_scan_received(self):
        with self._lock:
            self.last_scan_time = time.monotonic()

    def navigation_status(self):
        with self._lock:
            return {
                'autonomous_active': self.autonomous_active,
                'autonomous_status': self.autonomous_status,
                'scan_connected': time.monotonic() - self.last_scan_time < 0.5,
            }

    def get_command(self):
        with self._lock:
            return self.linear, self.angular, self.deadman_time, self.emergency_stop, self.command_status

    def get(self, name):
        with self._lock:
            if name == 'raw':
                return self.raw, self.raw_time
            if name == 'processed':
                return self.processed, self.processed_time
            return None, 0.0


class DashboardNode(Node):
    def __init__(self, store, template_path):
        super().__init__('rescue_rover_dashboard')
        self.declare_parameter('raw_topic', '/camera/image_raw')
        self.declare_parameter('processed_topic', '/camera/image_processed')
        self.declare_parameter('status_topic', '/camera/detection_status')
        self.declare_parameter('jpeg_quality', 80)
        self.declare_parameter('port', 8000)
        self.declare_parameter('command_topic', '/diff_drive_controller/cmd_vel')
        self.declare_parameter('max_linear', 0.5)
        self.declare_parameter('max_angular', 1.0)
        self.declare_parameter('deadman_timeout', 0.25)
        self.declare_parameter('scan_topic', '/scan')
        self.declare_parameter('odom_topic', '/diff_drive_controller/odom')
        self.declare_parameter('lidar_yaw', math.pi)
        self.declare_parameter('autonomous_speed', 0.12)

        self.store = store
        self.template_path = template_path
        self.bridge = CvBridge()
        quality = int(self.get_parameter('jpeg_quality').value)
        self.encode_params = [cv2.IMWRITE_JPEG_QUALITY, quality]

        raw_topic = self.get_parameter('raw_topic').value
        processed_topic = self.get_parameter('processed_topic').value
        status_topic = self.get_parameter('status_topic').value

        self.create_subscription(Image, raw_topic, self.raw_callback, 10)
        self.create_subscription(Image, processed_topic, self.processed_callback, 10)
        self.create_subscription(String, status_topic, self.status_callback, 10)
        scan_topic = self.get_parameter('scan_topic').value
        odom_topic = self.get_parameter('odom_topic').value
        self.create_subscription(LaserScan, scan_topic, self.scan_callback, qos_profile_sensor_data)
        self.create_subscription(Odometry, odom_topic, self.odom_callback, 10)

        command_topic = self.get_parameter('command_topic').value
        self.command_publisher = self.create_publisher(TwistStamped, command_topic, 10)
        self.deadman_timeout = float(self.get_parameter('deadman_timeout').value)
        self.watchdog_timer = self.create_timer(0.05, self.watchdog_callback)
        self.autonomy_timer = self.create_timer(0.1, self.autonomy_watchdog_callback)
        self.autonomous_speed = min(0.12, max(0.02, float(self.get_parameter('autonomous_speed').value)))
        self.lidar_yaw = float(self.get_parameter('lidar_yaw').value)
        self._last_scan_received = 0.0
        self._auto_seen_active = False
        self._scan_frames = 0
        self._odom_available = False
        self._odom_x = 0.0
        self._odom_y = 0.0
        self._odom_yaw = 0.0
        self._turn_target_yaw = None
        self._intersection_latched = False
        self._intersection_anchor = None
        self._turn_count = 0
        self.get_logger().info(f'Dashboard subscriptions: {raw_topic}, {processed_topic}')
        self.get_logger().info(f'Dashboard command publisher: {command_topic}')
        self.get_logger().info(f'Autonomy inputs: {scan_topic}, {odom_topic}')

    def encode_jpeg(self, image_message):
        frame = self.bridge.imgmsg_to_cv2(image_message, desired_encoding='bgr8')
        ok, encoded = cv2.imencode('.jpg', frame, self.encode_params)
        if not ok:
            raise RuntimeError('JPEG encoding failed')
        return encoded.tobytes()

    def raw_callback(self, message):
        try:
            self.store.set_raw(self.encode_jpeg(message))
        except Exception as error:
            self.get_logger().error(f'Raw image encoding failed: {error}')

    def processed_callback(self, message):
        try:
            self.store.set_processed(self.encode_jpeg(message))
        except Exception as error:
            self.get_logger().error(f'Processed image encoding failed: {error}')

    def status_callback(self, message):
        self.store.set_status(message.data)

    @staticmethod
    def wrap_angle(angle):
        return math.atan2(math.sin(angle), math.cos(angle))

    def odom_callback(self, message):
        position = message.pose.pose.position
        orientation = message.pose.pose.orientation
        self._odom_x = position.x
        self._odom_y = position.y
        sin_yaw = 2.0 * (orientation.w * orientation.z + orientation.x * orientation.y)
        cos_yaw = 1.0 - 2.0 * (orientation.y * orientation.y + orientation.z * orientation.z)
        self._odom_yaw = math.atan2(sin_yaw, cos_yaw)
        self._odom_available = True

    def scan_sectors(self, scan):
        values = []
        ranges = scan.ranges
        for index, measured in enumerate(ranges):
            if math.isfinite(measured) and scan.range_min <= measured <= scan.range_max:
                value = measured
            else:
                # Inf/zero are no-return or out-of-range values, not obstacles.
                value = scan.range_max
            angle = self.wrap_angle(scan.angle_min + index * scan.angle_increment + self.lidar_yaw)
            values.append((angle, value))

        def sector(center, half_width, use_min=False):
            selected = [distance for angle, distance in values
                        if abs(self.wrap_angle(angle - center)) <= half_width]
            if not selected:
                return scan.range_max
            selected.sort()
            if use_min:
                return selected[0]
            return selected[len(selected) // 2]

        valid_count = sum(1 for distance in ranges
                          if math.isfinite(distance) and scan.range_min <= distance <= scan.range_max)
        return {
            'valid_count': valid_count,
            'front': sector(0.0, math.radians(14), use_min=True),
            'left': sector(math.pi / 2, math.radians(24)),
            'right': sector(-math.pi / 2, math.radians(24)),
        }

    def scan_callback(self, message):
        now = time.monotonic()
        self._last_scan_received = now
        self.store.mark_scan_received()
        if not self.store.navigation_status()['autonomous_active']:
            self._auto_seen_active = False
            return

        if not self._auto_seen_active:
            self._auto_seen_active = True
            self._scan_frames = 0
            self._turn_target_yaw = None
            self._intersection_latched = False
            self._intersection_anchor = None
            self._turn_count = 0

        sectors = self.scan_sectors(message)
        if sectors['valid_count'] < 12:
            self.store.set_autonomous_command(0.0, 0.0, 'Waiting for valid LiDAR returns')
            return

        # Each LaserScan is a full 360-degree sweep. Collect three before moving.
        self._scan_frames += 1
        if self._scan_frames < 3:
            self.store.set_autonomous_command(0.0, 0.0, f'Scanning city {self._scan_frames}/3')
            return
        if not self._odom_available:
            self.store.set_autonomous_command(0.0, 0.0, 'Waiting for odometry')
            return

        self.navigate_from_scan(sectors)

    def navigate_from_scan(self, sectors):
        front = sectors['front']
        left = sectors['left']
        right = sectors['right']
        x, y = self._odom_x, self._odom_y

        # Release the intersection lock after moving clear of the junction.
        if self._intersection_latched and self._intersection_anchor is not None:
            distance = math.hypot(x - self._intersection_anchor[0], y - self._intersection_anchor[1])
            if distance >= 2.0:
                self._intersection_latched = False
                self._intersection_anchor = None

        if self._turn_target_yaw is not None:
            error = self.wrap_angle(self._turn_target_yaw - self._odom_yaw)
            if abs(error) <= 0.16:
                self._turn_target_yaw = None
                self._turn_count += 1
                self.store.set_autonomous_command(0.07, 0.0, f'Following right-hand route · {self._turn_count} turns')
            elif front < 0.42:
                self.store.set_autonomous_command(0.0, 0.0, 'Turn paused: obstacle too close')
            else:
                angular = max(-0.55, min(0.55, 1.25 * error))
                self.store.set_autonomous_command(0.0, angular, 'Turning to next street')
            return

        right_open = right >= 3.2
        left_open = left >= 3.2
        forward_open = front >= 1.2
        at_junction = right_open or left_open

        if at_junction and not self._intersection_latched:
            self._intersection_latched = True
            self._intersection_anchor = (x, y)
            # Right-hand rule: take a right branch first, then continue, then left.
            if right_open:
                self._turn_target_yaw = self.wrap_angle(self._odom_yaw - math.pi / 2)
                self.store.set_autonomous_command(0.0, -0.35, 'Taking right branch')
            elif forward_open:
                self.store.set_autonomous_command(self.autonomous_speed, 0.0, 'Continuing through intersection')
            elif left_open:
                self._turn_target_yaw = self.wrap_angle(self._odom_yaw + math.pi / 2)
                self.store.set_autonomous_command(0.0, 0.35, 'Taking left branch')
            return

        if front < 0.75:
            if right >= left and right > 0.8:
                self._turn_target_yaw = self.wrap_angle(self._odom_yaw - math.pi / 2)
                self.store.set_autonomous_command(0.0, -0.35, 'Avoiding obstacle on right')
            elif left > 0.8:
                self._turn_target_yaw = self.wrap_angle(self._odom_yaw + math.pi / 2)
                self.store.set_autonomous_command(0.0, 0.35, 'Avoiding obstacle on left')
            else:
                self._turn_target_yaw = self.wrap_angle(self._odom_yaw + math.pi)
                self.store.set_autonomous_command(0.0, 0.35, 'Dead end · turning around')
            return

        # Follow the right wall while keeping a 1.2 m clearance; slow near obstacles.
        angular = 0.0
        if right < 3.0:
            angular = max(-0.28, min(0.28, -0.28 * (right - 1.2)))
        speed = self.autonomous_speed if front >= 1.8 else self.autonomous_speed * 0.5
        label = f'Right-hand maze solve · {self._turn_count} turns'
        self.store.set_autonomous_command(speed, angular, label)

    def autonomy_watchdog_callback(self):
        navigation = self.store.navigation_status()
        if not navigation['autonomous_active']:
            self._auto_seen_active = False
            return
        if time.monotonic() - self._last_scan_received > 0.5:
            self.store.set_autonomous_command(0.0, 0.0, 'LiDAR stale · stopped')

    def watchdog_callback(self):
        linear, angular, deadman_time, emergency_stop, _ = self.store.get_command()
        now = time.monotonic()

        if emergency_stop:
            linear = 0.0
            angular = 0.0
        elif deadman_time == 0.0 or now - deadman_time > self.deadman_timeout:
            linear = 0.0
            angular = 0.0

        message = TwistStamped()
        message.header.stamp = self.get_clock().now().to_msg()
        message.header.frame_id = 'base_footprint'
        message.twist.linear.x = linear
        message.twist.angular.z = angular
        self.command_publisher.publish(message)


def main(args=None):
    rclpy.init(args=args)

    from ament_index_python.packages import get_package_share_directory
    from .dashboard_server import start_server

    share = get_package_share_directory('rescue_rover_dashboard')
    template_path = os.path.join(share, 'templates', 'index.html')

    store = FrameStore()
    node = DashboardNode(store, template_path)
    port = int(node.get_parameter('port').value)
    server = start_server(store, template_path, host='0.0.0.0', port=port)
    node.get_logger().info(f'Dashboard available at http://localhost:{port}')

    import threading
    ros_thread = threading.Thread(target=rclpy.spin, args=(node,), daemon=True)
    ros_thread.start()

    try:
        while rclpy.ok():
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
        node.destroy_node()
        rclpy.shutdown()
