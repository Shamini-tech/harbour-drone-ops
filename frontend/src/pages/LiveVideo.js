import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import "./LiveVideo.css";
import { FiArrowLeft } from "react-icons/fi";

const WS_URL = process.env.REACT_APP_WS_URL || "ws://localhost:8000";

function LiveVideo() {
  const navigate = useNavigate();
  const [frame, setFrame] = useState(null);
  const [alert, setAlert] = useState(null);

  useEffect(() => {
    const video = new WebSocket(`${WS_URL}/ws/video`);
    video.onmessage = (event) => {
      // backend sends BASE64 JPEG frames with the detection boxes drawn
      setFrame(`data:image/jpeg;base64,${event.data}`);
    };

    const alerts = new WebSocket(`${WS_URL}/ws/alerts`);
    alerts.onmessage = (event) => setAlert(JSON.parse(event.data));

    return () => {
      video.close();
      alerts.close();
    };
  }, []);

  const detections = alert ? alert.detections : [];

  return (
    <div className="live-container">
      <button className="back-btn" onClick={() => navigate(-1)}>
        <FiArrowLeft /> Back
      </button>

      <h1 className="live-title">Live Drone Video Feed</h1>
      <p className="live-sub">Camera feed with YOLOv8 object detection</p>

      <div className="video-box">
        {frame ? (
          <img src={frame} className="video-feed" alt="Drone Live Feed" />
        ) : (
          <div className="video-placeholder">
            <p>Waiting for camera frames...</p>
          </div>
        )}
      </div>

      <div className="status-panel">
        <div className="status-card">
          Alert: {alert ? alert.type.replace("_", " ") : "-"}
        </div>
        <div className="status-card">Objects: {detections.length}</div>
        <div className="status-card">
          {detections.length
            ? detections
                .map((d) => `${d.label} ${Math.round(d.confidence * 100)}%`)
                .join(", ")
            : "Nothing detected"}
        </div>
      </div>
    </div>
  );
}

export default LiveVideo;
