import cv2
import mediapipe as mp
import numpy as np
import pyautogui
import time

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

prev_y = None
cooldown = 0.5 
last_scroll_time = time.time()

def is_index_finger_up(lm):
    return lm[8][1] < lm[6][1]  

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        lm_list = [(int(lm.x * w), int(lm.y * h)) for lm in hand.landmark]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        if is_index_finger_up(lm_list):

            y = lm_list[8][1]  
            if prev_y is not None:
                delta = y - prev_y
                current_time = time.time()

                if current_time - last_scroll_time > cooldown:
                    if delta > 25:
                        print("Scroll Down")
                        pyautogui.scroll(-600)
                        last_scroll_time = current_time

                    elif delta < -25:
                        print("Scroll Up")
                        pyautogui.scroll(600)
                        last_scroll_time = current_time

            prev_y = y

        else:
            prev_y = None

    cv2.imshow("Hand Gesture Scroller", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
