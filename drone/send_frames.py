"""
Sends camera frames to the backend, standing in for the drone's camera.

    python drone/send_frames.py                  # laptop webcam
    python drone/send_frames.py --source a.mp4   # video file (loops)
    python drone/send_frames.py --source a.jpg   # single picture

Press Ctrl+C to stop.
"""
import argparse
import base64
import json
import sys
import time
import urllib.request

import cv2

IMAGE_TYPES = (".jpg", ".jpeg", ".png", ".bmp")


def frames(source):
    if source.lower().endswith(IMAGE_TYPES):
        picture = cv2.imread(source)
        if picture is None:
            sys.exit(f"Cannot open picture: {source}")
        while True:
            yield picture

    cap = cv2.VideoCapture(int(source) if source.isdigit() else source)
    if not cap.isOpened():
        sys.exit(f"Cannot open video source: {source}")
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # loop a video file
                ok, frame = cap.read()
                if not ok:
                    sys.exit("No more frames from the video source")
            yield frame
    finally:
        cap.release()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="0", help="camera number, video or picture")
    parser.add_argument("--fps", type=float, default=5)
    parser.add_argument("--url", default="http://127.0.0.1:8000/video/frame")
    args = parser.parse_args()

    print(f"Sending frames from {args.source} to {args.url}")
    for frame in frames(args.source):
        ok, buffer = cv2.imencode(".jpg", frame)
        if not ok:
            continue
        body = json.dumps({"frame_b64": base64.b64encode(buffer).decode("ascii")})
        request = urllib.request.Request(
            args.url, data=body.encode(), headers={"Content-Type": "application/json"}
        )
        try:
            urllib.request.urlopen(request, timeout=10).read()
        except OSError as error:
            print("Backend not reachable:", error)
            time.sleep(2)
        time.sleep(1 / args.fps)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped")
