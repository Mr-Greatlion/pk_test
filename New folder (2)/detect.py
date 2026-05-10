from ultralytics import YOLO
import os

# -------- SETTINGS --------
CUSTOM_MODEL = r"C:\Users\prade\Downloads\object_detection_project\best.pt"
PRETRAINED_MODEL = "yolov8n.pt"
IMAGE_PATH = r"C:\Users\prade\Downloads\object_detection_project\test.jpg"

# -------- CHECK IMAGE --------
if not os.path.exists(IMAGE_PATH):
    print("❌ Image not found. Check path.")
    exit()

# -------- LOAD MODEL --------
print("🔹 Trying custom trained model...")
model = YOLO(CUSTOM_MODEL)

# -------- RUN DETECTION --------
results = model(IMAGE_PATH, conf=0.25, save=True)

# -------- CHECK IF DETECTION EXISTS --------
detected = False
for r in results:
    if len(r.boxes) > 0:
        detected = True

# -------- FALLBACK --------
if not detected:
    print("⚠️ No detection from custom model. Using pretrained model...")
    model = YOLO(PRETRAINED_MODEL)
    results = model(IMAGE_PATH, conf=0.25, save=True)

# -------- FINAL OUTPUT --------
print("\n✅ Detection complete!")
print("📂 Output saved in: runs/detect/predict/")