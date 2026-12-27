# backend/video/stream_processor.py
import asyncio
import base64

import cv2

from backend.video.video_buffer import VideoBuffer
# The same object the WebSocket clients connect to
from backend.video.video_broadcast import broadcaster
from backend.ai.inference import infer_from_b64

# Small queue: a live feed should show recent frames, not a backlog
video_buffer = VideoBuffer(maxsize=2)


def draw_detections(img, detections):
    for det in detections:
        x, y, w, h = det["bbox"]
        text = f"{det['label']} {det['confidence']:.2f}"
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(img, text, (x, max(y - 8, 16)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    ok, buffer = cv2.imencode(".jpg", img)
    return base64.b64encode(buffer).decode("ascii") if ok else None


async def video_consumer_loop():
    """
    Background task: gets frames from the buffer, runs detection and
    broadcasts the annotated frame and the alert.
    """
    while True:
        frame_b64 = await video_buffer.get()
        try:
            # run in a thread so the model does not block the server
            detections, alert, img = await asyncio.to_thread(infer_from_b64, frame_b64)
            annotated = draw_detections(img, detections)
        except Exception as e:
            print("Inference error:", e)
            continue
        if annotated:
            await broadcaster.broadcast_video(annotated)
        await broadcaster.broadcast_alert(alert)
