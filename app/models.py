import time
from typing import List, Optional, Dict

class Task:
    def __init__(self, title: str, priority: str, id: Optional[int] = None, status: str = "PENDING"):
        self.id = id or int(time.time() * 1000)
        self.title = title
        self.priority = priority.upper()
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "status": self.status
        }

class Device:
    def __init__(self, label: str, ip: str, id: Optional[int] = None, status: str = "UNKNOWN", latency: str = "N/A", health_score: float = 100.0, risk_level: str = "STABLE"):
        self.id = id or int(time.time() * 1000)
        self.label = label
        self.ip = ip
        self.status = status
        self.latency = latency
        self.health_score = health_score
        self.risk_level = risk_level

    def to_dict(self):
        return {
            "id": self.id,
            "label": self.label,
            "ip": self.ip,
            "status": self.status,
            "latency": self.latency,
            "health_score": self.health_score,
            "risk_level": self.risk_level
        }
