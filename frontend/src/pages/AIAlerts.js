import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import "./AIAlerts.css";
import { FiArrowLeft, FiAlertTriangle } from "react-icons/fi";

const WS_URL = process.env.REACT_APP_WS_URL || "ws://localhost:8000";

const SEVERITY = {
  PERSON_DETECTED: "High",
  BOAT_DETECTED: "Medium",
  VEHICLE_DETECTED: "Medium",
  OBJECT_DETECTED: "Low",
};

function AIAlerts() {
  const navigate = useNavigate();
  const [rows, setRows] = useState([]);

  useEffect(() => {
    let lastType = null;
    const socket = new WebSocket(`${WS_URL}/ws/alerts`);

    socket.onmessage = (event) => {
      const alert = JSON.parse(event.data);
      // add a row only when the situation changes, not for every frame
      if (alert.type === lastType) return;
      lastType = alert.type;
      if (!SEVERITY[alert.type]) return;

      const row = {
        id: alert.timestamp,
        time: new Date(alert.timestamp).toLocaleTimeString(),
        type: alert.type.replace("_", " "),
        severity: SEVERITY[alert.type],
        objects: [...new Set(alert.detections.map((d) => d.label))].join(", "),
      };
      setRows((previous) => [row, ...previous].slice(0, 20));
    };

    return () => socket.close();
  }, []);

  return (
    <div className="alerts-container">

      {/* Back Button */}
      <button className="back-btn" onClick={() => navigate(-1)}>
        <FiArrowLeft size={18} /> Back
      </button>

      <h1 className="alerts-title">
        <FiAlertTriangle /> AI Alerts
      </h1>

      <p className="subtitle">
        Live detections from the camera feed, while this page is open.
      </p>

      <div className="alerts-table">
        <table>
          <thead>
            <tr>
              <th>Time</th>
              <th>Alert Type</th>
              <th>Severity</th>
              <th>Objects</th>
            </tr>
          </thead>

          <tbody>
            {rows.length === 0 && (
              <tr>
                <td colSpan="4">No alerts yet. Start the camera feed.</td>
              </tr>
            )}
            {rows.map((row) => (
              <tr key={row.id}>
                <td>{row.time}</td>
                <td>{row.type}</td>
                <td className={row.severity.toLowerCase()}>{row.severity}</td>
                <td>{row.objects}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

    </div>
  );
}

export default AIAlerts;
