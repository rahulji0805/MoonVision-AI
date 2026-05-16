import cv2
import numpy as np


class ZoneManager:
    def __init__(self):
        self.zone_points = []
        self.zone_active = False
        self.intrusion_detected = False

    def set_zone(self, points):
        self.zone_points = points
        self.zone_active = len(points) >= 3

    def _point_in_zone(self, x, y):
        polygon = np.array(self.zone_points, dtype=np.int32).reshape((-1, 1, 2))
        result = cv2.pointPolygonTest(polygon, (float(x), float(y)), False)
        return result >= 0

    def is_inside_zone(self, x1, y1, x2, y2):
        if not self.zone_active:
            return False

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        check_points = [
            (cx, y2), (cx, cy), (cx, y1),
            (x1, cy), (x2, cy),
        ]
        return any(self._point_in_zone(px, py) for px, py in check_points)

    def draw_zone(self, frame):
        if not self.zone_active:
            return frame

        polygon = np.array(self.zone_points, dtype=np.int32).reshape((-1, 1, 2))

        overlay = frame.copy()
        cv2.fillPoly(overlay, [polygon], (0, 0, 180))
        cv2.addWeighted(overlay, 0.25, frame, 0.75, 0, frame)

        color = (0, 0, 255) if self.intrusion_detected else (0, 165, 255)
        cv2.polylines(frame, [polygon], isClosed=True, color=color, thickness=2)

        lx, ly = self.zone_points[0]
        cv2.putText(frame, "RESTRICTED ZONE", (lx, ly - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        return frame

    def check_intrusion(self, frame, boxes):
        self.intrusion_detected = False

        for (x1, y1, x2, y2, conf) in boxes:
            if self.is_inside_zone(x1, y1, x2, y2):
                self.intrusion_detected = True
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                cv2.putText(frame, "!! INTRUDER !!", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        frame = self.draw_zone(frame)

        if self.intrusion_detected:
            cv2.rectangle(frame, (0, 0), (frame.shape[1], 50), (0, 0, 200), -1)
            cv2.putText(frame, "INTRUSION ALERT!", (10, 35),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255, 255, 255), 3)

        return frame, self.intrusion_detected