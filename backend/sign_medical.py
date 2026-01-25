import cv2
import os
import time
import numpy as np
from datetime import datetime
from ultralytics import YOLO

# ==============================
# CONFIGURATION
# ==============================
MODEL_PATH = "runs/detect/train2/weights/best.pt"   # <--- REPLACE IF NEEDED
DETECTION_THRESHOLD = 0.55                          # Confidence threshold
SMOOTHING_WINDOW = 7                                # Smoothing for predictions
MIN_HAND_AREA = 12000                               # Filters small, false detections
LOG_ENCODING = "utf-8"                              # Fix Unicode error

# ==============================
# LOGGING FUNCTION
# ==============================
def write_log(folder, message):
    logfile = os.path.join(folder, "session_log.txt")
    with open(logfile, "a", encoding=LOG_ENCODING, errors="ignore") as f:
        f.write(f"[{datetime.now()}] {message}\n")

# ==============================
# LABEL → MEANING MAP
# ==============================
LABEL_MAP = {
    "introduce": "Patient is introducing themselves.",
    "back_pain": "Patient reports: Back Pain.",
}

# ==============================
# SMOOTHING BUFFER
# ==============================
class LabelSmoother:
    def __init__(self, window=7):
        self.window = window
        self.buffer = []

    def update(self, label):
        self.buffer.append(label)
        if len(self.buffer) > self.window:
            self.buffer.pop(0)

        # return the most frequent label in buffer
        return max(set(self.buffer), key=self.buffer.count)

# ==============================
# MAIN HAND / GESTURE DETECTION
# ==============================
def detect_hand_gestures():
    print(f"Loading YOLO model from: {MODEL_PATH}")
    try:
        model = YOLO(MODEL_PATH)
    except Exception as e:
        print("❌ ERROR: Cannot load YOLO model:", e)
        return

    patient = input("Enter patient name: ").strip()
    patient_folder = os.path.join("patients", patient)
    os.makedirs(patient_folder, exist_ok=True)

    print(f"[LOG] === SESSION STARTED FOR {patient} ===")
    write_log(patient_folder, f"=== SESSION STARTED ({patient}) ===")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ ERROR: Camera not detected.")
        return

    smoother = LabelSmoother(window=SMOOTHING_WINDOW)
    last_logged_label = None
    no_motion_counter = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ ERROR: Frame not captured.")
            break

        # YOLO inference
        results = model(frame, verbose=False)[0]

        detected_label = None
        best_conf = 0
        best_box_area = 0

        # ==========================================
        # PROCESS DETECTIONS
        # ==========================================
        for box in results.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            label = model.names[cls]
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            area = (x2 - x1) * (y2 - y1)

            # FILTER OUT BAD DETECTIONS
            if conf < DETECTION_THRESHOLD:
                continue
            if area < MIN_HAND_AREA:
                continue

            # Keep highest-quality detection
            if conf > best_conf:
                best_conf = conf
                best_box_area = area
                detected_label = label

            # draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{label} {conf:.2f}",
                        (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, (0, 255, 0), 2)

        # ==========================================
        # SMOOTH LABEL PREDICTIONS
        # ==========================================
        if detected_label:
            final_label = smoother.update(detected_label)
            message = LABEL_MAP.get(final_label, f"Detected: {final_label}")

            cv2.putText(frame, f"Gesture: {message}",
                        (25, 50), cv2.FONT_HERSHEY_SIMPLEX,
                        1.0, (255, 255, 0), 3)

            # Log only if NEW gesture appears
            if final_label != last_logged_label:
                write_log(patient_folder, f"Gesture Detected: {message}")
                print("[LOG]", message)
                last_logged_label = final_label

            no_motion_counter = 0

        else:
            # No detection tracking
            no_motion_counter += 1
            if no_motion_counter > 20:
                cv2.putText(frame, "No gesture detected...",
                            (25, 50), cv2.FONT_HERSHEY_SIMPLEX,
                            1.0, (0, 0, 255), 2)

        # ==========================================
        # DISPLAY WINDOW
        # ==========================================
        cv2.imshow("Sign Language Medical Interpreter", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # End Session
    write_log(patient_folder, "=== SESSION ENDED ===")
    print("[LOG] === SESSION ENDED ===")

    cap.release()
    cv2.destroyAllWindows()


# ==============================
# RUN PROGRAM
# ==============================
if __name__ == "__main__":
    detect_hand_gestures()
