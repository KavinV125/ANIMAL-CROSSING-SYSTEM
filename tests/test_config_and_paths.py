"""Smoke tests for repository structure, model assets, and detector loading."""

import ast
from pathlib import Path
import unittest

import numpy as np

from src.detector import (
    DEFAULT_CLASSES_PATH,
    DEFAULT_CONFIG_PATH,
    DEFAULT_WEIGHTS_PATH,
    detect_objects,
    load_class_names,
    load_detector,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestRepositorySetup(unittest.TestCase):
    """Verify reorganized paths, model files, and detector pipeline."""

    def test_model_files_exist(self) -> None:
        for path in (
            DEFAULT_CLASSES_PATH,
            DEFAULT_CONFIG_PATH,
            DEFAULT_WEIGHTS_PATH,
            REPO_ROOT / "models" / "coco.names",
            REPO_ROOT / "models" / "ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt",
        ):
            self.assertTrue(path.is_file(), f"Missing expected model file: {path}")

    def test_load_class_names(self) -> None:
        names = load_class_names()
        self.assertEqual(names, ["Elephant"])

    def test_detector_loads_and_runs_on_blank_frame(self) -> None:
        net = load_detector()
        names = load_class_names()
        blank_frame = np.zeros((480, 640, 3), dtype=np.uint8)
        annotated, detections = detect_objects(net, names, blank_frame, draw=False)
        self.assertEqual(annotated.shape, (480, 640, 3))
        self.assertIsInstance(detections, list)

    def test_source_scripts_parse_cleanly(self) -> None:
        for script in (
            REPO_ROOT / "src" / "detector.py",
            REPO_ROOT / "src" / "detect_webcam.py",
            REPO_ROOT / "src" / "detect_webcam_fps.py",
            REPO_ROOT / "src" / "edge_rpi_node.py",
        ):
            source = script.read_text(encoding="utf-8")
            ast.parse(source, filename=str(script))


if __name__ == "__main__":
    unittest.main()
