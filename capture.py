#!/usr/bin/env python3
"""
Jetson Camera Capture
Supports CSI cameras (via GStreamer) and USB webcams.
"""

import cv2
import os
import argparse
from datetime import datetime


def gstreamer_pipeline(
    sensor_id=0,
    capture_width=1920,
    capture_height=1080,
    display_width=960,
    display_height=540,
    framerate=30,
    flip_method=0,
):
    return (
        f"nvarguscamerasrc sensor-id={sensor_id} ! "
        f"video/x-raw(memory:NVMM), width={capture_width}, height={capture_height}, "
        f"format=NV12, framerate={framerate}/1 ! "
        f"nvvidconv flip-method={flip_method} ! "
        f"video/x-raw, width={display_width}, height={display_height}, format=BGRx ! "
        f"videoconvert ! "
        f"video/x-raw, format=BGR ! appsink"
    )


def capture_image(output_dir="images", camera_type="usb", camera_index=0):
    os.makedirs(output_dir, exist_ok=True)

    if camera_type == "csi":
        print("Opening CSI camera via GStreamer pipeline...")
        cap = cv2.VideoCapture(gstreamer_pipeline(), cv2.CAP_GSTREAMER)
    else:
        print(f"Opening USB camera at index {camera_index}...")
        cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        print("Error: Could not open camera.")
        return None

    ret, frame = cap.read()
    cap.release()

    if not ret:
        print("Error: Failed to capture image.")
        return None

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(output_dir, f"capture_{timestamp}.jpg")
    cv2.imwrite(filename, frame)
    print(f"Image saved: {filename}")
    return filename


def capture_continuous(output_dir="images", camera_type="usb", camera_index=0, interval=5):
    """Capture images continuously at a given interval (seconds)."""
    import time

    os.makedirs(output_dir, exist_ok=True)
    print(f"Continuous capture every {interval}s. Press Ctrl+C to stop.")

    if camera_type == "csi":
        cap = cv2.VideoCapture(gstreamer_pipeline(), cv2.CAP_GSTREAMER)
    else:
        cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    try:
        while True:
            ret, frame = cap.read()
            if ret:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = os.path.join(output_dir, f"capture_{timestamp}.jpg")
                cv2.imwrite(filename, frame)
                print(f"Saved: {filename}")
            else:
                print("Warning: Failed to grab frame.")
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        cap.release()


def main():
    parser = argparse.ArgumentParser(description="Jetson Camera Capture Tool")
    parser.add_argument(
        "--mode",
        choices=["single", "continuous"],
        default="single",
        help="Capture mode: single shot or continuous (default: single)",
    )
    parser.add_argument(
        "--camera",
        choices=["usb", "csi"],
        default="usb",
        help="Camera type: usb webcam or CSI camera (default: usb)",
    )
    parser.add_argument(
        "--index",
        type=int,
        default=0,
        help="USB camera device index (default: 0)",
    )
    parser.add_argument(
        "--output",
        default="images",
        help="Output directory for saved images (default: images/)",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=5.0,
        help="Interval in seconds for continuous mode (default: 5)",
    )

    args = parser.parse_args()

    if args.mode == "single":
        capture_image(
            output_dir=args.output,
            camera_type=args.camera,
            camera_index=args.index,
        )
    elif args.mode == "continuous":
        capture_continuous(
            output_dir=args.output,
            camera_type=args.camera,
            camera_index=args.index,
            interval=args.interval,
        )


if __name__ == "__main__":
    main()
