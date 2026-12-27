# backend/ai/yolo_engine.py
"""
YOLOv8 object detection.
Exposes `load_model()` and `run_inference(model, image)`.

The weights (yolov8n.pt by default) are downloaded by Ultralytics on first run.
Set YOLO_MODEL or YOLO_CONF to change the model or the confidence threshold.
"""
import os

from ultralytics import YOLO

MODEL_PATH = os.getenv("YOLO_MODEL", "yolov8n.pt")
CONFIDENCE = float(os.getenv("YOLO_CONF", "0.4"))


def load_model(path=MODEL_PATH):
    # No silent fallback: if the model cannot load, the server should not
    # start and pretend that it is detecting things.
    return YOLO(path)


def run_inference(model, image_np):
    """
    image_np: HxWxC numpy uint8 (BGR, as returned by OpenCV)
    returns: list of dicts {label, confidence, bbox[x, y, w, h]}
    """
    result = model.predict(image_np, conf=CONFIDENCE, verbose=False)[0]
    detections = []
    for box in result.boxes:
        x1, y1, x2, y2 = (int(v) for v in box.xyxy[0].tolist())
        detections.append({
            "label": result.names[int(box.cls[0])],
            "confidence": round(float(box.conf[0]), 2),
            "bbox": [x1, y1, x2 - x1, y2 - y1],
        })
    return detections
