
# **Hand Gesture Scroller – README**

## **Overview**

This project lets you **scroll your computer screen using hand gestures** captured through your webcam.
It uses **MediaPipe Hands** to track your wrist movement and **PyAutoGUI** to trigger scrolling on your system.

When you move your hand **up or down**, the script automatically scrolls the page accordingly.

---

## **How It Works**

1. Your webcam captures the video stream.
2. MediaPipe detects the hand landmarks.
3. The script tracks the **wrist (landmark 0)**.
4. If the wrist moves:

   * **Down by 30+ pixels → Scroll Down**
   * **Up by 30+ pixels → Scroll Up**
5. A cooldown timer ensures scrolling doesn’t spam.

---

## **Technologies Used**

* **Python**
* **OpenCV** – Camera input and frame rendering
* **MediaPipe Hands** – Hand tracking
* **NumPy** – Basic calculations
* **PyAutoGUI** – Actual scrolling action
* **Time module** – Cooldown handling

---

## **Installation**

### **1. Install Dependencies**

Run this in your terminal:

```bash
pip install opencv-python mediapipe pyautogui numpy
```

---

## **How to Run**

```bash
python hand_scroller.py
```

Make sure your webcam is connected and accessible.

---

## **Controls**

| Gesture                       | Action      |
| ----------------------------- | ----------- |
| Move wrist **down** by 30+ px | Scroll Down |
| Move wrist **up** by 30+ px   | Scroll Up   |

> Press **ESC** anytime to exit the program.

---

## **Code Flow**

1. Initialize MediaPipe and OpenCV.
2. Capture video frame-by-frame.
3. Detect hand and extract wrist position.
4. Compare current and previous wrist Y-coordinates.
5. Trigger scroll events based on movement.
6. Display real-time tracking window.

---

## **Notes**

* This uses only the **wrist landmark**, so movement must be intentional.
* You need decent lighting for accurate hand detection.
* Works best when your hand is clearly visible in the frame.

---

## **Future Improvements**

* Use index finger for more precise control
* Add pinch-to-click gestures
* Add swipe left/right navigation
* Enable smooth continuous scrolling

