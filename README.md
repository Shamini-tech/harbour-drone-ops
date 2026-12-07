# DroneOps: Semi-Autonomous Drone Management Software for Harbour Operations

A software system for managing semi-autonomous drone operations in harbour zones. Users assign cargo or goods to be transported by a drone, operators monitor missions, and image-based obstacle detection supports safe navigation.

It acts as a control, monitoring and decision-support layer for drone-assisted cargo and inspection activities in restricted and sensitive environments such as harbours.

## Features

- Role-based access for **User** and **Operator**
- Dashboard with drone telemetry: battery, GPS, altitude and speed
- Quick actions: Take Off, Land and Return Home
- Cargo and goods assignment to drones
- Mission control: launch, waypoint setup and abort
- Live drone video feed page
- AI-assisted alerts for navigation and safety
- Mission and alert history with date selection and CSV download

## Architecture

| Layer | Details |
|---|---|
| Frontend | React.js, React Router, Context API, CSS |
| Backend | Python, FastAPI served with Uvicorn |
| AI | Object detection (YOLO engine), inference and post-processing, hybrid distance estimation that combines bounding-box size with depth, and an alert engine |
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

**3. Start the frontend**

```bash
cd frontend
npm install
npm start
```

Open http://localhost:3000

## Application scope

- Harbour logistics and cargo transfer
- Inspection and monitoring in port areas
- Academic and research-based drone software prototypes

## Project status

This is a prototype built for educational purposes. Some pages currently use sample data for demonstration.

## License

This project is developed for educational and prototype purposes.