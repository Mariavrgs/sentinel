from dataclasses import dataclass


@dataclass(slots=True)
class ProcessInfo:
    name: str
    pid: int
    cpu_percent: float
    ram_percent: float
    executable: str
    company: str
    status: str
    username: str
