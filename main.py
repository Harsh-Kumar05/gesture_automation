import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import cv2, time
from src.predict import predict_gesture
from src.automation import execute_action, GESTURE_NAMES
from config import CAMERA_INDEX

def main():
    cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    for i in range(5):
        cap.read()
    print("Camera chal rahi hai - Q dabao")
    gesture_display, display_timer = "", 0
    fps_time, fps, frame_num = time.time(), 0, 0
    while True:
        ret, frame = cap.read()
        if not ret:
            continue
        frame = cv2.flip(frame, 1)
        h, w = frame.shape[:2]
        frame_num += 1
        if frame_num % 15 == 0:
            fps = 15 / (time.time() - fps_time)
            fps_time = time.time()
        b = 300
        cx, cy = w // 2, h // 2
        x1, y1, x2, y2 = cx-b//2, cy-b//2, cx+b//2, cy+b//2
        roi = frame[y1:y2, x1:x2].copy()
        try:
            roi_out, gesture = predict_gesture(roi)
            frame[y1:y2, x1:x2] = roi_out
            if gesture:
                execute_action(gesture)
                if gesture in GESTURE_NAMES:
                    gesture_display = GESTURE_NAMES[gesture]
                    display_timer = time.time()
        except Exception as e:
            print(f"Error: {e}")
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, "Haath box mein rakho", (x1, y1-8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
        if gesture_display and (time.time() - display_timer) < 2:
            cv2.rectangle(frame, (0, h-85), (500, h-45), (0,0,0), -1)
            cv2.putText(frame, f"Action: {gesture_display}", (10, h-55), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)
        else:
            gesture_display = ""
        cv2.putText(frame, f"FPS:{fps:.0f}", (w-90, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)
        cv2.putText(frame, "0=ScDn 1=Vol+ 2=Vol- 3=ScUp 4=Play 5=Switch", (10, h-15), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (200,200,200), 1)
        cv2.imshow("Gesture Control System", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Main error: {e}")
        import traceback
        traceback.print_exc()
        input("Enter dabao...")