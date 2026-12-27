# Harbour Drone Ops (DroneOps)

A prototype for managing drone operations in harbour zones. A React web app gives operator and user views, and a FastAPI backend runs YOLOv8 object detection on a live camera feed and raises alerts.

No physical drone is connected: a webcam or video file stands in for the drone camera.

## Screenshots

**Live video with YOLOv8 detection** (face blurred)

![Live video feed with a detected person](docs/live-detection.jpg)

**AI alerts**

![AI alerts table](docs/ai-alerts.png)

**Operator dashboard** (telemetry values are samples)

![Operator dashboard](docs/dashboard.png)

## Features

**Working**

- Live video feed with YOLOv8 detection boxes
- Live alerts when a person, boat, vehicle or other object is detected
- Operator approval or rejection of cargo requests (not saved after a page reload)
- History view with date selection and CSV download (sample data)

**Interface only, not connected yet**

- Dashboard telemetry (battery, GPS, altitude, speed) shows sample values
- Take Off, Land and Return Home buttons
- Mission Control page and harbour map
- Requests made in the User view do not reach the Operator view
- Login is a demo, not real authentication

## Architecture

| Layer | Details |
|---|---|
| Frontend | React.js, React Router, Context API, CSS |
| Backend | Python, FastAPI served with Uvicorn |
| AI | YOLOv8 nano (Ultralytics) pretrained on the COCO dataset, with an alert engine. `backend/ai/models/main.py` is a separate experiment with depth-based distance estimation |
| Messaging | MQTT (Eclipse Mosquitto broker, `paho-mqtt`) and WebSocket telemetry |
| Video | Video buffer, router and WebSocket broadcast |
| Simulation | `simulation_drone` for generating drone data |
| Tools | Docker (MQTT broker), Git and GitHub |

## Project structure

```
backend/        FastAPI app, AI pipeline, telemetry, video and alert modules
frontend/       React web application
mosquitto/      MQTT broker configuration
simulation_drone/   Drone simulation
sim_assets/     Simulation assets
```

## How to run

You need Python 3.11, Node.js and Docker Desktop.

**1. Start the MQTT broker**

```bash
docker run -it --rm -p 127.0.0.1:1883:1883 eclipse-mosquitto mosquitto -c /mosquitto-no-auth.conf
```

**2. Start the backend**

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

API documentation: http://127.0.0.1:8000/docs

**3. Send camera frames** (in a second terminal, with the same virtual environment)

```bash
python drone/send_frames.py                   # laptop webcam
python drone/send_frames.py --source a.mp4    # or a video or picture
```

The model file `yolov8n.pt` is downloaded on the first backend start.

**4. Start the frontend**

```bash
cd frontend
npm install --legacy-peer-deps
npm start
```

Open http://localhost:3000, log in with `admin` / `1234` as **Operator**, then open **Live Video** or **AI Alerts**.

## Application scope

- Harbour logistics and cargo transfer
- Inspection and monitoring in port areas
- Academic and research-based drone software prototypes

## Limitations

- The detection model is general-purpose and has not been trained on harbour footage.
- This is a prototype built for educational purposes.

## Author

**Shamini S** - [GitHub](https://github.com/Shamini-tech)

## License

This project is developed for educational and prototype purposes.