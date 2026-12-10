import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cv2
import numpy as np
from collections import deque

BUFFER_SIZE    = 12
gesture_buffer = deque(maxlen=BUFFER_SIZE)


def get_thresh(roi):
    gray  = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    blur  = cv2.GaussianBlur(gray, (15, 15), 0)
    _, th = cv2.threshold(blur, 0, 255,
                          cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    k  = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    th = cv2.morphologyEx(th, cv2.MORPH_CLOSE, k, iterations=3)
    th = cv2.morphologyEx(th, cv2.MORPH_OPEN,  k, iterations=1)
    return th


def count_fingers_from_contour(contour, roi_h, roi_w):
    if contour is None or len(contour) < 20:
        return 0

    bx, by, bw, bh = cv2.boundingRect(contour)

    # Haath ka center
    M  = cv2.moments(contour)
    if M["m00"] == 0:
        return 0
    cx = int(M["m10"] / M["m00"])
    cy = int(M["m01"] / M["m00"])

    # Convex hull points — ye finger tips hain
    hull_pts = cv2.convexHull(contour, returnPoints=True)

    # Sirf top portion ke hull points lo — ye finger tips hain
    # Bottom 40% ignore karo — wahan palm hai
    top_cutoff = by + bh * 0.60
    tips = []
    for pt in hull_pts:
        px, py = pt[0]
        if py < top_cutoff:
            tips.append((px, py))

    if not tips:
        return 0

    # X axis pe sort karo
    tips.sort(key=lambda p: p[0])

    # Cluster karo — min distance = bounding box width / 8
    min_dist  = bw / 7.0
    clusters  = [[tips[0]]]

    for i in range(1, len(tips)):
        if tips[i][0] - clusters[-1][-1][0] > min_dist:
            clusters.append([tips[i]])
        else:
            clusters[-1].append(tips[i])

    finger_count = len(clusters)
    return min(finger_count, 5)


def predict_gesture(frame, hands=None):
    global gesture_buffer

    h, w    = frame.shape[:2]
    gesture = None

    thresh = get_thresh(frame)

    contours, _ = cv2.findContours(
        thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    hand_contour = None
    fingers      = 0

    if contours:
        # Sabse bada contour = haath
        c    = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(c)

        if area >= (h * w) * 0.05:
            hand_contour = c

            bx, by, bw, bh = cv2.boundingRect(hand_contour)

            # Contour + hull draw karo
            cv2.drawContours(frame, [hand_contour], -1, (0, 255, 0), 2)
            hull_draw = cv2.convexHull(hand_contour)
            cv2.drawContours(frame, [hull_draw], -1, (255, 0, 0), 1)
            cv2.rectangle(frame, (bx, by), (bx+bw, by+bh), (0, 255, 255), 1)

            fingers = count_fingers_from_contour(hand_contour, h, w)

    # Buffer
    gesture_buffer.append(str(fingers))

    confirmed = None
    if len(gesture_buffer) == BUFFER_SIZE:
        counts = {}
        for g in gesture_buffer:
            counts[g] = counts.get(g, 0) + 1
        best = max(counts, key=counts.get)
        if counts[best] >= int(BUFFER_SIZE * 0.6):
            confirmed = best

    if confirmed == "0" and hand_contour is None:
        confirmed = None

    gesture = confirmed

    finger_names = {
        "0": "FIST   - Scroll Down",
        "1": "ONE    - Volume Up",
        "2": "TWO    - Volume Down",
        "3": "THREE  - Scroll Up",
        "4": "FOUR   - Play/Pause",
        "5": "OPEN   - App Switch",
    }

    color = (0, 255, 0) if hand_contour is not None else (0, 0, 255)
    label = finger_names.get(str(fingers), "") if hand_contour is not None else "No Hand"

    cv2.putText(frame, f"Fingers: {label}",
                (10, 40), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, color, 2)

    cv2.putText(frame, f"Count: {fingers}",
                (10, 68), cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (200, 200, 0), 1)

    # Mask preview
    thumb     = cv2.resize(thresh, (100, 100))
    thumb_bgr = cv2.cvtColor(thumb, cv2.COLOR_GRAY2BGR)
    frame[0:100, w-100:w] = thumb_bgr

    return frame, gesture