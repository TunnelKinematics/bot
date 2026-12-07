#!/usr/bin/env python3
import cv2
import rclpy
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from sensor_msgs.msg import Image


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    node = Node('thermal')
    device = node.declare_parameter('device', '/dev/thermal').value
    cap = cv2.VideoCapture(device, cv2.CAP_V4L2)
    if not cap.isOpened():
        raise RuntimeError(f'cannot open {device}')
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'Y16 '))
    cap.set(cv2.CAP_PROP_CONVERT_RGB, 0)
    pub = node.create_publisher(Image, '/thermal/image_raw', 1)
    try:
        while rclpy.ok():
            ok, frame = cap.read()
            if not ok:
                raise RuntimeError(f'cannot read {device}')
            frame = frame[:120]  # PureThermal appends two telemetry rows to the Lepton's 160x120 image
            h, w = frame.shape
            msg = Image(height=h, width=w, encoding='mono16', step=2 * w, data=frame.tobytes())
            msg.header.frame_id = 'thermal_link'
            msg.header.stamp = node.get_clock().now().to_msg()
            pub.publish(msg)
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
