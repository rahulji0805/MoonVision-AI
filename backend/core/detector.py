from ultralytics import YOLO
import cv2


class HumanDetector:
    def __init__(self, confidence=0.5):
        self.model = YOLO("yolov8n.pt")
        self.confidence = confidence

    def detect(self, frame):
        results = self.model(frame, verbose=False)[0]
        boxes = []

        for box in results.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])

            if cls == 0 and conf >= self.confidence:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                boxes.append((x1, y1, x2, y2, conf))

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, f"Person {conf:.2f}", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        return frame, boxes