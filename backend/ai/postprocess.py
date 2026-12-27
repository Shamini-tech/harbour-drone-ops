# backend/ai/postprocess.py

VEHICLES = {"car", "truck", "bus", "motorcycle", "bicycle", "train"}


def to_alerts(detections):
    """
    detections: list of dicts {label, confidence, bbox}
    returns: alert string, the most important one first
    """
    labels = {d["label"].lower() for d in detections}
    if "person" in labels:
        return "PERSON_DETECTED"
    if "boat" in labels:
        return "BOAT_DETECTED"
    if labels & VEHICLES:
        return "VEHICLE_DETECTED"
    if labels:
        return "OBJECT_DETECTED"
    return "NO_THREAT"
