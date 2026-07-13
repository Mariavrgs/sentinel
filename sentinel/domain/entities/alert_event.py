from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class AlertEvent:
    timestamp: datetime
    title: str
    message: str
    severity: str
