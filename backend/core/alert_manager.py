import cv2
import os
import wave
import struct
import math
import winsound
import threading
from datetime import datetime
from database import log_alert

SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "../../data/screenshots")
ALARM_WAV_PATH = os.path.join(os.path.dirname(__file__), "../../data/alarm.wav")


def generate_alarm_wav(path, frequency=1000, duration=1.0, volume=32000):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    sample_rate = 44100
    num_samples = int(sample_rate * duration)
    with wave.open(path, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        for i in range(num_samples):
            value = int(volume * math.sin(2 * math.pi * frequency * i / sample_rate))
            f.writeframes(struct.pack('<h', value))


generate_alarm_wav(ALARM_WAV_PATH)


class AlertManager:
    def __init__(self, alarm_delay_seconds=5, screenshot_cooldown=5):
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        self.alarm_delay_seconds = alarm_delay_seconds
        self.screenshot_cooldown = screenshot_cooldown
        self.zone_entry_time = None
        self.alarm_active = False
        self.alarm_thread = None
        self.last_screenshot_time = None

    def save_screenshot(self, frame):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(SCREENSHOT_DIR, f"intrusion_{timestamp}.jpg")
        cv2.imwrite(filepath, frame)
        return filepath

    def _screenshot_cooldown_passed(self):
        if self.last_screenshot_time is None:
            return True
        return (datetime.now() - self.last_screenshot_time).total_seconds() >= self.screenshot_cooldown

    def _sound_alarm(self):
        while self.alarm_active:
            winsound.PlaySound(ALARM_WAV_PATH, winsound.SND_FILENAME)

    def start_alarm(self):
        if not self.alarm_active:
            self.alarm_active = True
            self.alarm_thread = threading.Thread(target=self._sound_alarm, daemon=True)
            self.alarm_thread.start()

    def stop_alarm(self):
        if self.alarm_active:
            self.alarm_active = False
            winsound.PlaySound(None, winsound.SND_PURGE)

    def update(self, frame, intrusion, persons_detected):
        if intrusion:
            if self.zone_entry_time is None:
                self.zone_entry_time = datetime.now()

            time_in_zone = (datetime.now() - self.zone_entry_time).total_seconds()

            if time_in_zone >= self.alarm_delay_seconds:
                self.start_alarm()
                if self._screenshot_cooldown_passed():
                    path = self.save_screenshot(frame)
                    log_alert(persons_detected, path)
                    self.last_screenshot_time = datetime.now()

            return time_in_zone
        else:
            if self.zone_entry_time is not None:
                self.zone_entry_time = None
                self.stop_alarm()
            return 0