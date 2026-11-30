"""Raspberry Pi edge-node script combining PIR/IR sensors, OLED alerts, and YOLOv4 detection."""

from pathlib import Path
import sys
import time

import board
import busio
import cv2
import RPi.GPIO as GPIO
from adafruit_ssd1306 import SSD1306_I2C
from PIL import Image, ImageDraw, ImageFont

if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.detector import detect_objects, load_class_names, load_detector

# ------------------- GPIO Setup -------------------
PIR_SENSOR_PIN = 17
IR_SENSOR_PIN = 27

# ------------------- Video Setup -------------------
VIDEO_DURATION = 10
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS = 10


def clear_oled(oled: SSD1306_I2C) -> None:
    """Clear the OLED screen."""
    oled.fill(0)
    oled.show()


def display_message(oled: SSD1306_I2C, message: str, duration: float = 3.0) -> None:
    """Display a message on the OLED screen for a given duration."""
    clear_oled(oled)

    image = Image.new("1", (oled.width, oled.height))
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 10)
    except IOError:
        font = ImageFont.load_default()

    draw.text((10, 20), message, font=font, fill=255)
    oled.image(image)
    oled.show()

    time.sleep(duration)
    clear_oled(oled)


def record_video(cap: cv2.VideoCapture, oled: SSD1306_I2C) -> None:
    """Record a short video clip when an animal is detected."""
    video_filename = "animal_crossing.mp4"
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(video_filename, fourcc, FPS, (FRAME_WIDTH, FRAME_HEIGHT))

    print(f"Recording started: {video_filename}")
    display_message(oled, "Recording...", duration=VIDEO_DURATION)

    start_time = time.time()
    while time.time() - start_time < VIDEO_DURATION:
        ret, frame = cap.read()
        if ret:
            out.write(frame)
            cv2.imshow("Recording...", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    out.release()
    print("Recording saved.")
    display_message(oled, "Recording Saved!", duration=2)


def main() -> None:
    """Initialize hardware peripherals and run the edge detection loop."""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(PIR_SENSOR_PIN, GPIO.IN)
    GPIO.setup(IR_SENSOR_PIN, GPIO.IN)

    i2c = busio.I2C(board.SCL, board.SDA)
    oled = SSD1306_I2C(128, 64, i2c)

    class_names = load_class_names()
    net = load_detector()

    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
    print("System Initialized: Waiting for Motion and Object Detection...")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                continue

            frame, detections = detect_objects(net, class_names, frame)
            detected_objects = [label for _, label in detections]

            if GPIO.input(PIR_SENSOR_PIN) and GPIO.input(IR_SENSOR_PIN) and detected_objects:
                detected_text = f"Detected: {', '.join(detected_objects)}"
                print(detected_text)
                display_message(oled, detected_text, duration=3)
                record_video(cap, oled)

            cv2.imshow("Object Detection", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

            time.sleep(0.5)
    except KeyboardInterrupt:
        print("Exiting Program...")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        GPIO.cleanup()


if __name__ == "__main__":
    main()
