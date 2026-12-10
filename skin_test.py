import cv2
import numpy as np

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
print("Haath green box mein rakho - SPACE dabao - Q se quit")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame  = cv2.flip(frame, 1)
    h, w   = frame.shape[:2]
    cx, cy = w // 2, h // 2

    cv2.rectangle(frame, (cx-40, cy-40), (cx+40, cy+40), (0, 255, 0), 2)
    cv2.putText(frame, "Haath yahan rakho - SPACE dabao",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imshow("Skin Test", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord(" "):
        roi = frame[cy-40:cy+40, cx-40:cx+40]
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        ycr = cv2.cvtColor(roi, cv2.COLOR_BGR2YCrCb)
        h_mean = cv2.mean(hsv)
        y_mean = cv2.mean(ycr)
        print(f"HSV   H={h_mean[0]:.1f} S={h_mean[1]:.1f} V={h_mean[2]:.1f}")
        print(f"YCrCb Y={y_mean[0]:.1f} Cr={y_mean[1]:.1f} Cb={y_mean[2]:.1f}")
        print("Yeh values copy karo!")

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()