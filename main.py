import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import time
import pyautogui

base_options = python.BaseOptions(model_asset_path="hand_landmarker.task")

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1
)

detector = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)
screen_w, screen_h = pyautogui.size()

prev = 0
clicking = False
prev_mouse_x = 0
prev_mouse_y = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    curr = time.time()
    if curr - prev < 0.03:
        continue
    prev = curr
    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (640, 480))

    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)

    result = detector.detect(mp_image)

    if result.hand_landmarks:
      for hand in result.hand_landmarks:

        # Draw all landmarks
        for lm in hand:
            h, w, _ = frame.shape
            px = int(lm.x * w)
            py = int(lm.y * h)
            cv2.circle(frame, (px, py), 5, (0, 255, 0), -1)

        # Index finger tip (landmark 8)
        index_tip = hand[8]
        thumb_tip = hand[4]

        x = int(index_tip.x * w)
        y = int(index_tip.y * h)

        thumb_x = int(thumb_tip.x * w)
        thumb_y = int(thumb_tip.y * h)

        distance = ((x - thumb_x) ** 2 + (y - thumb_y) ** 2) ** 0.5

        if distance < 40:
           if not clicking:
              pyautogui.click()
              clicking = True
        else:
            clicking = False
        cv2.circle(frame, (x, y), 10, (0, 0, 255), -1)
        
        mouse_x = screen_w * index_tip.x
        mouse_y = screen_h * index_tip.y

        smooth_x = prev_mouse_x + (mouse_x - prev_mouse_x) / 5
        smooth_y = prev_mouse_y + (mouse_y - prev_mouse_y) / 5

        pyautogui.moveTo(smooth_x, smooth_y)

        prev_mouse_x = smooth_x
        prev_mouse_y = smooth_y
        print("Index Finger:", x, y)
    cv2.imshow("Hand Gesture Control", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()