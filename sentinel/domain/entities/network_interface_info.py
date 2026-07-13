from dataclasses import dataclass


@dataclass(slots=True)
class NetworkInterfaceInfo:
    name: str
    ip_address: str
    gateway: str
    dns_servers: list[str]
    mac_address: str
    speed_mbps: int
    packets_sent: int
    packets_recv: int
    connections: int
    open_ports: list[int]
