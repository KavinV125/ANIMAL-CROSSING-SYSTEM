<!-- IMAGE: Project banner or hero logo featuring Team STROMBREAKERS / ElephantTrack branding, 1200px wide (suggested: assets/banner.png) -->
<p align="center">
  <img src="Screenshot 2025-04-21 073813.png" width="700" alt="ElephantTrack — AI & IoT Human-Elephant Conflict Prevention System Banner">
</p>

<h1 align="center">ElephantTrack — AI & IoT Human-Elephant Conflict (HEC) Prevention System</h1>

<p align="center">
  <strong>Real-time elephant movement detection, LoRa mesh alerting, and adaptive deterrence for Chhattisgarh conflict hotspots.</strong>
</p>

<p align="center">
  <!-- TODO: Replace placeholder badge URLs with your actual repository badges -->
  <img src="https://img.shields.io/badge/SIH%202025-SIH25167-blue" alt="SIH 2025 Problem Statement SIH25167">
  <img src="https://img.shields.io/badge/Category-Hardware%20%7C%20Smart%20Automation-orange" alt="Category">
  <img src="https://img.shields.io/badge/License-TODO-lightgrey" alt="License">
  <img src="https://img.shields.io/badge/Build-TODO-lightgrey" alt="Build Status">
</p>

---

## 📑 Table of Contents

- [Overview / Problem Statement](#-overview--problem-statement)
- [Key Features](#-key-features)
- [Demo / Screenshots](#-demo--screenshots)
- [Architecture / How It Works](#-architecture--how-it-works)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [Results / Evaluation](#-results--evaluation)
- [Limitations & Future Work](#-limitations--future-work)
- [Contributing](#-contributing)
- [License](#-license)
- [Author / Contact / Acknowledgements](#-author--contact--acknowledgements)

---

## 🌍 Overview / Problem Statement

**Problem Statement ID:** `SIH25167` (Smart India Hackathon 2025 — Smart Automation / Hardware)

Human-Elephant Conflict (HEC) in Chhattisgarh causes crop damage, property loss, and risks to both human lives and wild elephants near villages, agricultural fields, roads, and railway tracks.

**Current Gap:** Existing monitoring and prevention systems are often too costly (e.g., ~₹1.5–2 lakh per unit for imported solutions like TrailGuard AI), suffer from limited coverage in remote no-network zones, or produce false alarms due to single-sensor reliance.

**Our Solution:** An affordable AI + IoT platform that combines **geophone–camera dual verification** at the edge, **GPS + LoRaWAN elephant collars**, a **LoRa mesh network with GSM backup**, **real-time web and mobile alerting**, and **non-harmful automatic deterrents**. Designed to reduce human-elephant conflict by **40%** at roughly **90% lower cost** than existing imported systems.

---

## ✨ Key Features

- **Dual-Sensor Edge AI Verification:** Combines seismic geophone signal processing (SVM) and camera-based computer vision (Ultralytics / TensorFlow / OpenCV) on a Raspberry Pi to confirm elephant presence with low latency and fewer false alarms.
- **LoRa Mesh + GSM Backup:** Ensures reliable alert delivery in remote forest and rural no-network zones.
- **GPS + LoRaWAN Elephant Collars:** Solar/battery-powered ESP32 collars on leading or problematic male elephants for real-time herd movement tracking and corridor analysis.
- **Automated Non-Harmful Deterrents:** Triggers chili-smoke, AI-based adaptive repellent sounds, and sirens at geofenced hotspots (villages, railway tracks, crop fields).
- **Offline & Online Community Alerts:** Dispatches real-time location alerts via SMS, WhatsApp, sirens, and the **Elephant Alert** mobile app.
- **Centralized Monitoring & Geofencing Dashboard:** Displays active sensors, confirmed movements, AI detection accuracy, activity heatmaps, and migration pattern insights for forest departments and local volunteers.
- **Solar-Powered & Customizable:** Static nodes are solar-powered and adaptable in deterrent type, alert mode, and deployment density.

---

## 📱 Demo / Screenshots

<!-- IMAGE: Web monitoring dashboard screenshot from Page 3 of the PDF showing Active Sensors, Confirmed Movements, AI Detection Accuracy, and Elephant Activity Heatmap (suggested: assets/dashboard-demo.png) -->
![Elephant Monitoring Dashboard](PASTE_IMAGE_LINK_HERE)

<!-- IMAGE: Mobile app mockup ("Elephant Alert" Alerts Feed) from Page 2 of the PDF showing color-coded Green/Yellow/Red proximity alerts (suggested: assets/mobile-app-alerts.png) -->
![Elephant Alert Mobile App](PASTE_IMAGE_LINK_HERE)

<!-- IMAGE: Edge AI detection and geophone signal processing preview from Page 3 of the PDF showing bounding boxes on elephants and processed waveform peaks (suggested: assets/edge-ai-detection.png) -->
![Edge AI Detection and Geophone Signal](PASTE_IMAGE_LINK_HERE)

<!-- TODO: Add links to live prototype demos (App Prototype, Dashboard Prototype, Hardware Initial Prototype) referenced on Page 3 of the PDF -->

---

## 🏗️ Architecture / How It Works

<!-- IMAGE: Full 7-stage Technical Approach system architecture diagram from Page 3 of the PDF (suggested: assets/architecture.png) -->
![System Architecture Diagram](PASTE_IMAGE_LINK_HERE)

The system follows a **Detect → Verify → Transmit → Alert → Deter + Track** pipeline:

1. **Field Hardware Layer:**
   - **Static Nodes** (solar + battery powered) deploy a camera and geophone connected to a Raspberry Pi via an ADS1115 ADC.
   - **Elephant Collars** (ESP32, GPS, LoRaWAN, GSM, solar + battery) transmit herd GPS coordinates over the mesh.
2. **Signal Processing & Edge AI Verification:**
   - Image processing runs locally using Ultralytics, TensorFlow, and OpenCV.
   - Seismic vibrations from the geophone are digitized via ADS1115 and classified with an SVM model.
   - Dual verification confirms elephant presence before raising an alert.
3. **Data Transmission Layer:** Alert messages with GPS location are packaged for transmission over LoRaWAN / GSM.
4. **LoRa + Mesh Network:** Mesh nodes relay alerts across dense forest and no-network zones with node redundancy.
5. **Backend Server:** Ingests telemetry and alerts via MQTT and Flask/Django APIs into MongoDB.
6. **Monitoring Dashboard:** Visualizes real-time alerts, sensor health, geofences, and OpenStreetMap activity heatmaps.
7. **Community App & Automatic Deterrents:** Sends offline/online alerts (SMS, WhatsApp, mobile app, sirens) and activates chili-smoke or AI-based repellent sounds.

---

## 🛠️ Tech Stack

### Hardware
| Component | Role |
| :--- | :--- |
| **Raspberry Pi** | Edge AI compute unit for static field nodes |
| **ESP32** | Microcontroller for elephant tracking collars |
| **Camera** | Visual elephant detection (dual verification) |
| **Geophone + ADS1115** | Ground vibration sensing and 16-bit ADC conversion |
| **LoRaWAN Module** | Long-range, low-power mesh communication |
| **GPS & GSM Modules** | Location tracking and cellular backup alerting |
| **Solar Panel + Battery** | Off-grid power for static nodes and collars |

### Software & ML
| Layer | Technologies |
| :--- | :--- |
| **ML & Computer Vision** | Python, Ultralytics, TensorFlow, OpenCV, SVM, Google Colab |
| **Data Pipeline** | Flask, MQTT |
| **Backend & Database** | Django, MongoDB |
| **Frontend & Mobile** | React.JS, Flutter |
| **Mapping** | OpenStreetMap |

---

## 📁 Project Structure

<!-- TODO: Update this directory tree to match your actual repository files once code is added -->
```text
.
├── assets/                  # Diagrams, screenshots, and README images
├── edge-ai/                 # Raspberry Pi camera + geophone SVM detection scripts
├── collar-firmware/         # ESP32 GPS + LoRaWAN + GSM collar firmware
├── backend/                 # Django, Flask, MQTT pipeline, and MongoDB models
├── frontend/                # React.JS monitoring dashboard (OpenStreetMap)
├── mobile-app/              # Flutter "Elephant Alert" mobile application
└── README.md
```

---

## ⚙️ Installation & Setup

<!-- TODO: Add repository URL, hardware wiring diagrams, and step-by-step installation commands for the Raspberry Pi Edge AI node, ESP32 collar firmware, Django/Flask/MQTT backend, React.JS dashboard, and Flutter app. -->

```bash
# TODO: Replace with actual repository clone and setup commands
git clone <PASTE_REPO_URL_HERE>
```

---

## 🚀 Usage

<!-- TODO: Add commands to start the MQTT broker, Flask/Django backend, React dashboard, Flutter app, and Edge AI inference service, along with expected outputs. -->

---

## 📊 Results / Evaluation

The following metrics and cost comparisons are reported in the project proposal:

### Cost & Performance Comparison
| Metric | Proposed System | Existing Systems (e.g., TrailGuard AI) |
| :--- | :--- | :--- |
| **Cost per Static Node** | ~₹15,000 | ~₹1.5–2 lakh |
| **Cost per Elephant Collar** | ~₹6,000–8,000 (GPS, LoRa, battery, optional solar) | — |
| **Overall Cost Reduction** | **~90% lower cost** | Baseline |
| **HEC Reduction Target** | **40% reduction** in human-elephant conflict | — |
| **Prototype AI Detection Accuracy** | **96.8%** (shown on dashboard prototype) | — |

### Expected Social & Economic Impact
- **Zero human casualties** in monitored areas with 24/7 real-time community alerts.
- **Non-harmful deterrents** preserving elephant welfare.
- **Reduced expenditure** for forest departments and railways on conflict management and compensation claims.
- **SDG Alignment:** Supports **SDG 15 (Life on Land)** and **SDG 13 (Climate Action)**.

<!-- IMAGE: Impact & Benefits comparison graphic from Page 5 of the PDF (suggested: assets/impact-benefits.png) -->
![Impact and Benefits](PASTE_IMAGE_LINK_HERE)

---

## ⚠️ Limitations & Future Work

### Known Challenges & Mitigation Strategies
| Challenge | Mitigation Strategy |
| :--- | :--- |
| **Dense forest signal attenuation** | LoRa mesh network with node redundancy and GSM backup |
| **Animal habituation to deterrents** | AI-generated adaptive deterrent sound/smoke patterns |
| **Local community adoption** | Community engagement, volunteer maintenance, and training programs |

### Future Work
- Pilot deployment in Chhattisgarh railway and village conflict hotspots.
- Scaling across **5 states** facing similar human-elephant conflicts.
- Leveraging collar and node data for **migration pattern insights** and wildlife corridor planning.

---

## 🤝 Contributing

<!-- TODO: Add contribution guidelines (e.g., fork, branch naming, PR process, code style) and link to CONTRIBUTING.md -->
Contributions are welcome! Please open an issue or submit a pull request to discuss proposed changes.

---

## 📄 License

<!-- TODO: Specify the project license (e.g., MIT, Apache-2.0) and add a LICENSE file to the repository root -->
This project's license is currently **TBD**.

---

## 👥 Author / Contact / Acknowledgements

- **Team Name:** STROMBREAKERS
- **Team ID:** `108617`
- **Event:** Smart India Hackathon (SIH) 2025 — Problem Statement `SIH25167`
- **Maintainers / Contact:** <!-- TODO: Add team member names, GitHub handles, and contact email -->

### References & Inspiration
- Tamil Nadu AI-enabled Elephant Collision Prevention System (Madukkarai, Coimbatore District)
- ElephanTTrackinG — Indigenous GPS tracking system for elephants
- One Earth, *"WildEyes AI: helping to save wild elephants and prevent human-elephant conflict"* (Oct 24, 2021)
- World Economic Forum, *"Are these thermal 'selfies' the key to tackling elephant-human conflict?"* (June 2, 2025)
- Chhattisgarh Elephant-Human Conflict Report (March 2025)

