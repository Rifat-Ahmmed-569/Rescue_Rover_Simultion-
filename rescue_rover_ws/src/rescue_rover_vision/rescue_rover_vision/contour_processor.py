import cv2
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String


class ContourProcessor(Node):
    """Minimal configurable contour demo for learning OpenCV ROS integration."""

    def __init__(self):
        super().__init__('contour_processor')

        self.declare_parameter('input_topic', '/camera/image_raw')
        self.declare_parameter('output_topic', '/camera/image_processed')
        self.declare_parameter('status_topic', '/camera/detection_status')
        self.declare_parameter('canny_low', 50)
        self.declare_parameter('canny_high', 150)
        self.declare_parameter('minimum_area', 300)

        input_topic = self.get_parameter('input_topic').value
        output_topic = self.get_parameter('output_topic').value
        status_topic = self.get_parameter('status_topic').value

        self.bridge = CvBridge()
        self.subscription = self.create_subscription(Image, input_topic, self.image_callback, 10)
        self.image_publisher = self.create_publisher(Image, output_topic, 10)
        self.status_publisher = self.create_publisher(String, status_topic, 10)

        self.get_logger().info(f'Listening on {input_topic}')
        self.get_logger().info(f'Publishing processed images on {output_topic}')

    def image_callback(self, image_message):
        try:
            frame = self.bridge.imgmsg_to_cv2(image_message, desired_encoding='bgr8')
        except Exception as error:
            self.get_logger().error(f'CvBridge conversion failed: {error}')
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        canny_low = int(self.get_parameter('canny_low').value)
        canny_high = int(self.get_parameter('canny_high').value)
        minimum_area = int(self.get_parameter('minimum_area').value)

        edges = cv2.Canny(blurred, canny_low, canny_high)
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        detected = 0
        for contour in contours:
            area = cv2.contourArea(contour)
            if area < minimum_area:
                continue

            x, y, width, height = cv2.boundingRect(contour)
            cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), 2)
            cv2.putText(frame, f'{area:.0f}', (x, max(y - 5, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            detected += 1

        processed_message = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        processed_message.header = image_message.header
        self.image_publisher.publish(processed_message)

        status = String()
        status.data = f'detected={detected}'
        self.status_publisher.publish(status)


def main(args=None):
    rclpy.init(args=args)
    node = ContourProcessor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
