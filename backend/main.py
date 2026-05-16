import cv2
import base64
import asyncio
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import socketio

from core.detector import HumanDetector
from core.zone_manager import ZoneManager
from core.alert_manager import AlertManager
from database import init_db, get_all_alerts

# --- setup ---
init_db()

sio = socketio.AsyncServer(async_mode="asgi", cors_allowed_origins="*")

# --- AI components ---
detector = HumanDetector(confidence=0.5)
zone = ZoneManager()
alert = AlertManager(alarm_delay_seconds=5, screenshot_cooldown=5)

# --- camera ---
cap = cv2.VideoCapture(0)
frame_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

x1, y1 = frame_w // 4, frame_h // 4
x2, y2 = 3 * frame_w // 4, 3 * frame_h // 4
zone.set_zone([(x1, y1), (x2, y1), (x2, y2), (x1, y2)])

monitoring = False


async def stream_loop():
    global monitoring
    while True:
        if monitoring and cap.isOpened():
            ret, frame = cap.read()
            if ret:
                frame, boxes = detector.detect(frame)
                frame, intrusion = zone.check_intrusion(frame, boxes)
                time_in_zone = alert.update(frame, intrusion, len(boxes))

                _, buffer = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
                frame_b64 = base64.b64encode(buffer).decode("utf-8")

                await sio.emit("frame", {
                    "image": frame_b64,
                    "persons": len(boxes),
                    "intrusion": intrusion,
                    "time_in_zone": round(time_in_zone, 1),
                    "alarm_active": alert.alarm_active,
                    "alarm_delay": alert.alarm_delay_seconds,
                })
        await asyncio.sleep(0.033)


@asynccontextmanager
async def lifespan(app: FastAPI):
    asyncio.create_task(stream_loop())
    yield
    cap.release()


app = FastAPI(lifespan=lifespan)
combined_app = socketio.ASGIApp(sio, app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/alerts")
def get_alerts():
    rows = get_all_alerts()
    return [{"id": r[0], "timestamp": r[1], "persons": r[2], "screenshot": r[3]} for r in rows]


@app.post("/monitoring/start")
def start_monitoring():
    global monitoring
    monitoring = True
    return {"status": "started"}


@app.post("/monitoring/stop")
def stop_monitoring():
    global monitoring
    monitoring = False
    alert.stop_alarm()
    return {"status": "stopped"}


@sio.event
async def connect(sid, environ):
    pass

@sio.event
async def disconnect(sid):
    pass


if __name__ == "__main__":
    uvicorn.run("main:combined_app", host="0.0.0.0", port=8000, reload=False)