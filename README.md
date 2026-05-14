# MoonVision-AI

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
git clone https://github.com/your-username/MoonVision-AI.git
cd MoonVision-AI
```

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Environment Setup

Create a `.env` file inside `backend/`:

```
CAMERA_SOURCE=0
CONFIDENCE_THRESHOLD=0.5
SCREENSHOT_DIR=../data/screenshots
```

---

## Usage

### Basic Usage

```bash
python backend/main.py
```

### With Dashboard

```bash
# Terminal 1 — start backend
uvicorn backend.main:app --reload

# Terminal 2 — start frontend
cd frontend && npm run dev
```

### With Custom Zone

```python
from backend.zone_manager import ZoneManager

zone = ZoneManager()
zone.set_zone([(100, 100), (400, 100), (400, 400), (100, 400)])
zone.start_monitoring()
```

---

## Features Implemented

### Core Features

-  Real-time human detection (YOLOv8)
-  Bounding boxes with confidence scores
-  Custom restricted zone definition
-  Intrusion detection and alert trigger
-  Auto-screenshot on intrusion event
-  SQLite event logging with timestamps
-  Live video feed streaming via Socket.IO
-  React dashboard with live feed and alert history

### Detection Capabilities

1. Human Detection — YOLOv8 person class identification
2. Zone Intrusion — polygon-based restricted area monitoring
3. Movement Tracking — frame-to-frame bounding box tracking

### Dashboard Controls

| Control | Action |
|---|---|
| Start Monitoring | Begin live detection |
| Stop Monitoring | Pause detection |
| Set Zone | Draw restricted area on feed |
| Clear Logs | Reset alert history |
| View Screenshots | Browse saved intrusion captures |

---

## Architecture

```
MoonVision-AI/
├── Camera Feed (Webcam / IP Camera / Video File)
│   └── OpenCV Frame Capture
│       └── YOLOv8 Detection Engine
│           └── Zone Manager (intrusion check)
│               ├── Alert Manager (screenshot + log)
│               └── FastAPI Server
│                   └── Socket.IO (real-time stream)
│                       └── React Dashboard (UI)
│
├── backend/
│   ├── main.py              # FastAPI entry point
│   ├── detector.py          # YOLOv8 detection logic
│   ├── zone_manager.py      # Zone definition & intrusion check
│   ├── alert_manager.py     # Alert trigger & screenshot saving
│   ├── database.py          # SQLite log management
│   └── config.py            # Environment config
│
├── frontend/
│   ├── src/
│   │   ├── components/      # Dashboard UI components
│   │   └── App.jsx
│   └── package.json
│
└── data/
    ├── screenshots/         # Auto-saved intrusion images
    └── logs.db              # SQLite database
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