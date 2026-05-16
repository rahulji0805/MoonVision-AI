<div align="center">

# 🌙 MoonVision AI

### Real-Time AI Security & Surveillance System

![Demo](assets/MoonVision%20AI.gif)

</div>

---

**Course:** Computer Vision / AI Security Systems  
**Technology:** Python, YOLOv8, OpenCV, FastAPI, React.js, SQLite

---

## Project Overview

A real-time AI-powered security and surveillance system that watches a live camera feed and intelligently analyzes what it sees — going far beyond traditional CCTV recording.

This project demonstrates understanding of:

- Real-time video capture and frame processing
- Object detection using deep learning (YOLOv8)
- Custom zone-based intrusion detection logic
- Full-stack development with FastAPI and React
- Real-time data streaming using Socket.IO
- Event logging and database management with SQLite

---

## Why MoonVision AI?

Traditional CCTV systems only record footage.  
MoonVision AI adds intelligence by understanding events in real time and generating automated alerts using AI-powered computer vision.

---

## System Requirements

- Python 3.8+
- Node.js 16+
- Webcam or IP Camera
- 4GB RAM minimum (8GB recommended)
- GPU optional (CPU works, GPU improves speed)

---

## Installation

```bash
git clone https://github.com/rahulji0805/MoonVision-AI.git
cd MoonVision-AI
pip install -r requirements.txt
```

### Backend

```bash
cd backend
python main.py
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

---

## Usage

1. Start the backend — `python main.py` inside `backend/`
2. Start the frontend — `npm run dev` inside `frontend/`
3. Open `http://localhost:5173`
4. Press **Start** to begin live monitoring
5. Walk into the restricted zone — intrusion alert triggers after 5 seconds
6. Press **Stop** to end monitoring

---

## Features Implemented

### Core Features

- ✅ Real-time human detection using YOLOv8
- ✅ Bounding boxes with confidence scores
- ✅ Custom restricted zone monitoring
- ✅ Intrusion detection with instant alert on screen
- ✅ 5-second timer before alarm sounds — avoids false triggers
- ✅ Audible alarm through system speakers
- ✅ Auto-screenshot saved on every intrusion event
- ✅ SQLite event logging with timestamps
- ✅ Live video feed streamed to dashboard via Socket.IO
- ✅ React dashboard with live feed, zone status, and alert history

### Detection Capabilities

1. Human Detection — YOLOv8 person class identification
2. Zone Intrusion — polygon-based restricted area monitoring
3. Multi-point bounding box check — alert fires as soon as person enters zone

### Dashboard

| Element | Description |
|---|---|
| Live Feed | Real-time camera stream with overlays |
| LIVE / IDLE badge | Shows current monitoring status |
| Persons Detected | Count of people in frame |
| Zone Status | CLEAR or BREACH |
| Total Alerts | Number of intrusion events logged |
| Alert Log | Timestamped history of all intrusions |
| Start / Stop | Controls for monitoring |

---

## Architecture

```
Camera Feed (Webcam / IP Camera / Video File)
        │
        ▼
  OpenCV Frame Capture
        │
        ▼
  YOLOv8 Detection Engine
        │
        ▼
  Zone Manager (intrusion check)
        │
   ┌────┴────┐
  YES        NO
   │          │
   ▼          ▼
Alert Manager  Normal Display
(alarm + screenshot + log)
   │
   ▼
FastAPI Server
   │
   ▼
Socket.IO (real-time stream)
   │
   ▼
React Dashboard
```

```
MoonVision-AI/
├── backend/
│   ├── main.py              # FastAPI entry point
│   ├── database.py          # SQLite log management
│   └── core/
│       ├── detector.py      # YOLOv8 detection logic
│       ├── zone_manager.py  # Zone definition & intrusion check
│       └── alert_manager.py # Alarm, screenshot & logging
├── frontend/
│   └── src/
│       └── App.jsx          # React dashboard
├── assets/
│   └── MoonVision AI.gif             # Demo GIF
├── data/
│   ├── screenshots/         # Auto-saved intrusion images
│   └── logs.db              # SQLite database
├── requirements.txt
└── README.md
```

---

## Key Concepts Demonstrated

1. **Computer Vision** — Real-time frame capture, object detection, bounding box rendering
2. **Deep Learning** — YOLOv8 model inference for person detection
3. **Full-Stack Development** — FastAPI backend + React frontend
4. **Real-Time Systems** — Socket.IO for live feed and instant alert streaming
5. **Embedded Deployment** — Designed to extend to Raspberry Pi as a standalone device

---

## Future Plans

- [ ] Face recognition — known vs unknown person alerts
- [ ] Suspicious activity detection using pose estimation
- [ ] Crowd density monitoring
- [ ] Night vision enhancement (low-light processing)
- [ ] Email / SMS alert integration
- [ ] Multi-camera support
- [ ] Raspberry Pi deployment as standalone security device

---

## Author

**Rahul Bhukal**  
Department of Electronics and Communication Engineering  
Deenbandhu Chhotu Ram University of Science and Technology

## License

MIT