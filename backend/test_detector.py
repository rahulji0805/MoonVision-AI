import cv2
import sys
import os

sys.path.append(os.path.dirname(__file__))

from core.detector import HumanDetector
from core.zone_manager import ZoneManager
from core.alert_manager import AlertManager
from database import init_db

init_db()

detector = HumanDetector(confidence=0.5)
zone = ZoneManager()
alert = AlertManager(alarm_delay_seconds=5, screenshot_cooldown=5)

cap = cv2.VideoCapture(0)
frame_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

x1, y1 = frame_w // 4, frame_h // 4
x2, y2 = 3 * frame_w // 4, 3 * frame_h // 4
zone.set_zone([(x1, y1), (x2, y1), (x2, y2), (x1, y2)])

print("[MoonVision] System started. Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame, boxes = detector.detect(frame)
    frame, intrusion = zone.check_intrusion(frame, boxes)
    time_in_zone = alert.update(frame, intrusion, len(boxes))

    # show timer on screen when person is in zone
    if intrusion and time_in_zone > 0:
        remaining = max(0, alert.alarm_delay_seconds - time_in_zone)
        if remaining > 0:
            timer_text = f"Alarm in: {remaining:.1f}s"
            color = (0, 165, 255)
        else:
            timer_text = "ALARM ACTIVE"
            color = (0, 0, 255)

        cv2.putText(frame, timer_text, (frame_w - 220, 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.putText(frame, f"Persons: {len(boxes)}", (10, frame_h - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 200, 255), 2)

    cv2.imshow("MoonVision AI", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()