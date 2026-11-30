"""Shared YOLOv4 elephant/object detection utilities."""

from pathlib import Path
from typing import List, Optional, Sequence, Tuple

import cv2

REPO_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = REPO_ROOT / "models"

DEFAULT_CLASSES_PATH = MODELS_DIR / "coco1.names"
DEFAULT_CONFIG_PATH = MODELS_DIR / "yolov4-obj.cfg"
DEFAULT_WEIGHTS_PATH = MODELS_DIR / "yolov4-obj_1000.weights"


def load_class_names(class_file: Path = DEFAULT_CLASSES_PATH) -> List[str]:
    """Load newline-separated class labels from disk."""
    return [line.strip() for line in Path(class_file).read_text(encoding="utf-8").splitlines() if line.strip()]


def load_detector(
    config_path: Path = DEFAULT_CONFIG_PATH,
    weights_path: Path = DEFAULT_WEIGHTS_PATH,
    input_size: Tuple[int, int] = (320, 320),
) -> cv2.dnn_DetectionModel:
    """Initialize and configure the OpenCV DNN YOLOv4 detection model."""
    for path in (config_path, weights_path):
        if not Path(path).is_file():
            raise FileNotFoundError(f"Required model file not found: {path}")

    net = cv2.dnn_DetectionModel(str(weights_path), str(config_path))
    net.setInputSize(*input_size)
    net.setInputScale(1.0 / 127.5)
    net.setInputMean((127.5, 127.5, 127.5))
    net.setInputSwapRB(True)
    return net


def detect_objects(
    net: cv2.dnn_DetectionModel,
    class_names: Sequence[str],
    img,
    threshold: float = 0.45,
    nms: float = 0.2,
    draw: bool = True,
    target_objects: Optional[Sequence[str]] = None,
):
    """Run object detection on a frame and optionally draw bounding boxes."""
    class_ids, confs, bbox = net.detect(img, confThreshold=threshold, nmsThreshold=nms)
    allowed = set(target_objects) if target_objects else set(class_names)
    detections = []

    if len(class_ids) != 0:
        for class_id, confidence, box in zip(class_ids.flatten(), confs.flatten(), bbox):
            idx = int(class_id)
            if not (0 <= idx < len(class_names)):
                continue
            class_name = class_names[idx]
            if class_name not in allowed:
                continue

            detections.append([box, class_name])
            if draw:
                cv2.rectangle(img, box, color=(0, 255, 0), thickness=2)
                cv2.putText(
                    img,
                    class_name.upper(),
                    (box[0] + 10, box[1] + 30),
                    cv2.FONT_HERSHEY_COMPLEX,
                    0.8,
                    (0, 255, 0),
                    2,
                )
                cv2.putText(
                    img,
                    f"{confidence * 100:.2f}%",
                    (box[0] + 10, box[1] + 60),
                    cv2.FONT_HERSHEY_COMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                )

    return img, detections
