<p align="center">
  <img src="assets/images/web-app/argus-hero-banner.png" width="760" alt="ARGUS — The All-Seeing Shield for the Wild hero banner">
</p>

<h1 align="center">ElephantTrack (ARGUS) — AI &amp; IoT Human–Elephant Conflict Prevention System</h1>

<p align="center">
  <strong>Real-time elephant detection, LoRa mesh alerting, and adaptive deterrence for wildlife corridors and rural hotspots.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/SIH%202025-SIH25167-blue" alt="SIH 2025 Problem Statement SIH25167">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/OpenCV-YOLOv4-5C3EE8?logo=opencv&logoColor=white" alt="OpenCV YOLOv4">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
</p>

---

## Overview

Human–Elephant Conflict (HEC) near forest fringes, agricultural fields, roads, and railway tracks puts both human lives and wild elephants at risk. Existing commercial monitoring systems are often cost-prohibitive (~₹1.5–2 lakh per unit), depend heavily on cellular connectivity that is unavailable in dense forest zones, or trigger false alarms from single-sensor setups.

**ElephantTrack / ARGUS** (built for Smart India Hackathon 2025, Problem Statement `SIH25167`, by **Team STROMBREAKERS**) is an affordable, edge-first AI + IoT platform combining **camera-based YOLOv4 detection**, **PIR/IR and seismic geophone verification**, **LoRa mesh + GSM alerting**, and **web/mobile command interfaces** to deliver timely warnings and non-harmful deterrence.

---

## Demo & Screenshots

### Edge AI Elephant Detection
<p align="center">
  <img src="assets/images/demos/elephant-herd-detection.png" width="720" alt="YOLOv4 elephant herd detection showing bounding boxes and 90-93% confidence scores on a rural road">
  <br>
  <em>Real-time YOLOv4 detection identifying an elephant herd crossing a road with 90–93% confidence.</em>
</p>

### Hardware Prototype
<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/images/hardware/benchtop-hardware-setup.jpg" width="100%" alt="Benchtop Raspberry Pi, webcam, LCD display, and laptop presentation setup">
      <br>
      <sub><b>Benchtop Edge Node Setup:</b> Raspberry Pi, USB webcam, 16x2 LCD, and live terminal inference.</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/images/hardware/lcd-warning-prototype.jpg" width="100%" alt="16x2 LCD wired to Raspberry Pi displaying Animal Detected Warning">
      <br>
      <sub><b>Local Alert Output:</b> 16x2 LCD displaying <code>Animal Detected Warning!</code> upon trigger.</sub>
    </td>
  </tr>
</table>

### Web Monitoring Dashboard (ARGUS PRO)
<table>
  <tr>
    <td align="center" width="33%">
      <img src="assets/images/web-app/threat-matrix-overview.png" width="100%" alt="ARGUS PRO Threat Matrix overview with live satellite map and railway intrusion alert">
      <br>
      <sub><b>Threat Matrix &amp; Live Map:</b> Real-time railway intrusion and movement alerts.</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/images/web-app/sensor-network-dashboard.png" width="100%" alt="ARGUS PRO Sensor Network topology and master device list showing RSSI and battery">
      <br>
      <sub><b>Sensor Network Topology:</b> LoRa gateway/node health, RSSI, and power telemetry.</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/images/web-app/anti-poaching-patrol-view.png" width="100%" alt="ARGUS PRO Anti-Poaching tactical map, acoustic signature, and patrol unit tracking">
      <br>
      <sub><b>Patrol Command View:</b> Tactical map, acoustic threat matching, and ranger dispatch.</sub>
    </td>
  </tr>
</table>

### Mobile App (Elephant Alert)
<table>
  <tr>
    <td align="center" width="25%">
      <img src="assets/images/mobile-app/alerts-feed.jpeg" width="100%" alt="Elephant Alert mobile app Alerts Feed with Green, Yellow, and Red proximity filters">
      <br>
      <sub><b>Alerts Feed:</b> Color-coded proximity alerts.</sub>
    </td>
    <td align="center" width="25%">
      <img src="assets/images/mobile-app/info-hub.jpeg" width="100%" alt="Elephant Info Hub showing behaviour articles, migration patterns, and safety guidelines">
      <br>
      <sub><b>Info Hub:</b> Migration &amp; safety guidelines.</sub>
    </td>
    <td align="center" width="25%">
      <img src="assets/images/mobile-app/sos-alert.jpeg" width="100%" alt="SOS Alert System screen showing elephant detected within 500m and emergency call button">
      <br>
      <sub><b>SOS Alert:</b> 500m proximity warning &amp; emergency call.</sub>
    </td>
    <td align="center" width="25%">
      <img src="assets/images/mobile-app/alert-confirmation.jpeg" width="100%" alt="Alert Confirmation screen showing community broadcast delivery stats">
      <br>
      <sub><b>Alert Confirmation:</b> Village broadcast &amp; reach stats.</sub>
    </td>
  </tr>
</table>

---

## Key Features

- **Edge Computer Vision:** Custom-trained YOLOv4 (`yolov4-obj`) running locally via OpenCV DNN for low-latency elephant detection.
- **Multi-Sensor Verification:** Combines camera inference with PIR/IR motion sensors (and seismic geophone/thermal concepts in the full ARGUS architecture) to minimize false positives.
- **On-Device Feedback & Recording:** Displays alerts on an I2C OLED / LCD screen and records 10-second MP4 clips when motion and elephant presence are confirmed.
- **Off-Grid Mesh Communication:** Designed for LoRa mesh relay with GSM backup across no-network forest corridors.
- **Centralized & Community Alerting:** Pairs ranger command dashboards (`ARGUS PRO`) with the `Elephant Alert` mobile interface for local residents.

---

## Architecture / How It Works

<p align="center">
  <img src="assets/images/diagrams/argus-system-architecture.png" width="760" alt="ARGUS 3-stage architecture: Multi-Modal Sensing, Core Node Sensor Fusion, and Actionable Intel via LoRa Mesh">
</p>

1. **Multi-Modal Sensing:** Field nodes capture visual frames alongside motion/seismic signals (PIR, IR, geophone, acoustic/thermal).
2. **Edge Core Node Fusion:** Inference runs locally at the source (`src/edge_rpi_node.py`)—confirming elephant presence before raising an alert, avoiding heavy video uploads and false alarms.
3. **Actionable Intel & Alerting:** Confirmed events trigger local OLED/LCD warnings, video capture, and LoRa mesh / community alerts to rangers and nearby villages.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Edge AI & Vision** | Python, OpenCV (`cv2.dnn_DetectionModel`), YOLOv4 (`yolov4-obj`) |
| **Edge Hardware** | Raspberry Pi, USB Webcam, PIR &amp; IR Sensors, SSD1306 I2C OLED (`RPi.GPIO`, `adafruit-ssd1306`, `Pillow`) |
| **System Architecture (Planned / UI Prototypes)** | ESP32 + LoRaWAN + GSM + GPS Collars, MQTT, Django/Flask, MongoDB, React.js, Flutter |

---

## Project Structure

```text
ANIMAL-CROSSING-SYSTEM/
├── .gitattributes                         # Git LFS tracking for *.weights
├── .gitignore                             # Python, media, and OS ignore rules
├── CONTRIBUTING.md                        # Contribution workflow and guidelines
├── LICENSE                                # MIT License
├── README.md                              # Project documentation
├── requirements.txt                       # Python dependencies
├── src/
│   ├── detector.py                        # Shared YOLOv4 model loader & inference helper
│   ├── detect_webcam.py                   # Live webcam elephant detection
│   ├── detect_webcam_fps.py               # Live webcam detection with FPS overlay
│   └── edge_rpi_node.py                   # Raspberry Pi PIR/IR + OLED + video recording node
├── models/
│   ├── coco.names                         # Standard COCO class labels
│   ├── coco1.names                        # Custom single-class label ("Elephant")
│   ├── ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt
│   ├── yolov4-obj.cfg                     # YOLOv4 network configuration
│   └── yolov4-obj_1000.weights            # Pre-trained YOLOv4 weights (Git LFS)
├── tests/
│   └── test_config_and_paths.py           # Smoke tests for model paths, syntax, and inference
├── docs/
│   └── sih-2025/                          # SIH 2025 final presentation & proposal PDF
│       ├── 25167-ele-final.pdf
│       └── 25167-final.pptx
└── assets/
    └── images/                            # Organized visual assets (demos, diagrams, hardware, UI)
        ├── demos/
        ├── diagrams/
        ├── events/
        ├── hardware/
        ├── mobile-app/
        └── web-app/
```

---

## Getting Started

### Prerequisites
- Python 3.10 or higher
- [Git LFS](https://git-lfs.com/) (required to pull `models/yolov4-obj_1000.weights`)
- A webcam (for desktop testing) or Raspberry Pi with PIR/IR sensors and SSD1306 OLED (for edge deployment)

### Installation

```bash
git clone https://github.com/Kavin-V/ANIMAL-CROSSING-SYSTEM.git
cd ANIMAL-CROSSING-SYSTEM
git lfs pull
pip install -r requirements.txt
```

> **Raspberry Pi Edge Node:** Uncomment and install the Raspberry Pi dependencies in `requirements.txt` (`RPi.GPIO`, `adafruit-blinka`, `adafruit-circuitpython-ssd1306`).

### Usage

Run live webcam detection:
```bash
python src/detect_webcam.py
```

Run live webcam detection with an FPS counter:
```bash
python src/detect_webcam_fps.py
```

Run the Raspberry Pi edge node (on Raspberry Pi hardware with GPIO + I2C OLED connected):
```bash
python src/edge_rpi_node.py
```

Press `q` in the OpenCV window to exit.

---

## Testing

Run the repository smoke tests (verifies model files, script syntax, and YOLOv4 model loading/inference on a test frame):

```bash
python -m unittest discover -s tests -v
```

---

## Roadmap

- [ ] Integrate ESP32 LoRaWAN + GPS collar firmware into the repository
- [ ] Add MQTT telemetry bridge and backend API services
- [ ] Connect `ARGUS PRO` React dashboard and `Elephant Alert` Flutter app source code
- [ ] Field pilot deployment in Chhattisgarh wildlife corridors

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

---

## License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

## Contact & Acknowledgements

- **Team:** STROMBREAKERS (Team ID: `108617`) — Smart India Hackathon 2025 (`SIH25167`)
- **Showcase Event:** IIITDM Kancheepuram — Samgatha × Vashisht '25

<details>
<summary>Event Photos &amp; Recognition</summary>
<br>
<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/images/events/iiitdm-team-photo.jpg" width="100%" alt="Team STROMBREAKERS at IIITDM Kancheepuram Samgatha x Vashisht 2025">
      <br>
      <sub>Team at IIITDM Kancheepuram (Samgatha × Vashisht '25)</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/images/events/iiitdm-participation-certificate.png" width="100%" alt="Certificate of Participation awarded to Kavin V at Samgatha x Vashisht 25">
      <br>
      <sub>Participation Certificate — Samgatha × Vashisht '25</sub>
    </td>
  </tr>
</table>
</details>
