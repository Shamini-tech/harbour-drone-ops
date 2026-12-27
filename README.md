# DroneOps: Semi-Autonomous Drone Management Software for Harbour Operations

A software system for managing semi-autonomous drone operations in harbour zones. Users assign cargo or goods to be transported by a drone, operators monitor missions, and image-based obstacle detection supports safe navigation.

It acts as a control, monitoring and decision-support layer for drone-assisted cargo and inspection activities in restricted and sensitive environments such as harbours.

## Features

- Separate **User** and **Operator** views (demo login, not real authentication)
- Dashboard layout for drone telemetry: battery, GPS, altitude and speed (sample values)
- Quick actions: Take Off, Land and Return Home
- Cargo and goods assignment to drones
- Mission control: launch, waypoint setup and abort
- Live video feed with YOLOv8 detection boxes, using a webcam or video file as the drone camera
- Live alerts when a person, boat, vehicle or other object is detected
- Mission and alert history with date selection and CSV download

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
docker run -it -p 1883:1883 eclipse-mosquitto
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
npm install
npm start
```

Open http://localhost:3000, log in with `admin` / `1234` as **Operator**, then open **Live Video** or **AI Alerts**.

## Application scope

- Harbour logistics and cargo transfer
- Inspection and monitoring in port areas
- Academic and research-based drone software prototypes

## Project status

This is a prototype built for educational purposes.

- Object detection is real, but the model is general-purpose and has not been trained on harbour footage.
- Dashboard telemetry, missions and history use sample data.
- No physical drone is connected.

## License

This project is developed for educational and prototype purposes.