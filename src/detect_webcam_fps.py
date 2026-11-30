"""Webcam-based elephant detection with live FPS overlay."""

from pathlib import Path
import sys
import time

import cv2

if __package__ is None:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.detector import detect_objects, load_class_names, load_detector


def main() -> None:
    """Run live webcam elephant detection and display FPS."""
    class_names = load_class_names()
    net = load_detector()

    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)
    prev_time = 0.0

    try:
        while True:
            success, img = cap.read()
            if not success:
                print("Failed to capture frame from webcam.")
                break

            curr_time = time.time()
            fps = 1.0 / (curr_time - prev_time) if prev_time != 0.0 else 0.0
            prev_time = curr_time

            result, _ = detect_objects(net, class_names, img, threshold=0.45, nms=0.2)
            cv2.putText(
                result,
                f"FPS: {int(fps)}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2,
            )
            cv2.imshow("Elephant Detection (FPS)", result)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
