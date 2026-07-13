from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class SystemSnapshot:
    timestamp: datetime
    cpu_percent: float
    ram_percent: float
    disk_percent: float
    temperature: float | None
    network_sent: float
    network_recv: float
    uptime_seconds: int
    active_processes: int
    active_services: int
    username: str
    os_name: str
    kernel_version: str
