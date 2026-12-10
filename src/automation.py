import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
import ctypes
import pyautogui
from config import COOLDOWN_SECONDS

def volume_up():
    ctypes.windll.user32.keybd_event(0xAF, 0, 0, 0)
    ctypes.windll.user32.keybd_event(0xAF, 0, 2, 0)
    print(">>> Volume Up")

def volume_down():
    ctypes.windll.user32.keybd_event(0xAE, 0, 0, 0)
    ctypes.windll.user32.keybd_event(0xAE, 0, 2, 0)
    print(">>> Volume Down")

def scroll_up():
    pyautogui.scroll(5)
    print(">>> Scroll Up")

def scroll_down():
    pyautogui.scroll(-5)
    print(">>> Scroll Down")

def switch_app():
    hwnd = ctypes.windll.user32.FindWindowW(None, "Gesture Control System")
    if hwnd:
        ctypes.windll.user32.ShowWindow(hwnd, 6)
    time.sleep(0.4)
    ctypes.windll.user32.keybd_event(0x12, 0, 0, 0)
    time.sleep(0.15)
    ctypes.windll.user32.keybd_event(0x09, 0, 0, 0)
    time.sleep(0.15)
    ctypes.windll.user32.keybd_event(0x09, 0, 2, 0)
    time.sleep(0.15)
    ctypes.windll.user32.keybd_event(0x12, 0, 2, 0)
    print(">>> App Switched")

def play_pause():
    ctypes.windll.user32.keybd_event(0xB3, 0, 0, 0)
    ctypes.windll.user32.keybd_event(0xB3, 0, 2, 0)
    print(">>> Play/Pause")

# ─────────────────────────────────────────
# Finger count se action map
# 0 = Fist       → Scroll Down
# 1 = One finger → Volume Up
# 2 = Two finger → Volume Down
# 3 = Three      → Scroll Up
# 4 = Four       → Play/Pause
# 5 = Open hand  → App Switch
# ─────────────────────────────────────────
GESTURE_ACTIONS = {
    "0": scroll_down,
    "1": volume_up,
    "2": volume_down,
    "3": scroll_up,
    "4": play_pause,
    "5": switch_app,
}

GESTURE_NAMES = {
    "0": "Scroll Down  (Fist)",
    "1": "Volume Up    (1 finger)",
    "2": "Volume Down  (2 fingers)",
    "3": "Scroll Up    (3 fingers)",
    "4": "Play/Pause   (4 fingers)",
    "5": "App Switch   (Open hand)",
}

last_action_time = 0

def execute_action(gesture):
    global last_action_time
    now = time.time()
    if gesture in GESTURE_ACTIONS and (now - last_action_time) > COOLDOWN_SECONDS:
        try:
            GESTURE_ACTIONS[gesture]()
            last_action_time = now
        except Exception as e:
            print(f"Action error: {e}")