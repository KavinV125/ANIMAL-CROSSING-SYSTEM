"""Webcam-based elephant detection using YOLOv4 and OpenCV."""

from pathlib import Path
import sys

import cv2

if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.detector import detect_objects, load_class_names, load_detector


def main() -> None:
    """Run live webcam elephant detection until 'q' is pressed."""
    class_names = load_class_names()
    net = load_detector()

    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)

    try:
        while True:
            success, img = cap.read()
            if not success:
                print("Failed to capture frame from webcam.")
                break

            result, _ = detect_objects(net, class_names, img, threshold=0.45, nms=0.2)
            cv2.imshow("Elephant Detection", result)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
