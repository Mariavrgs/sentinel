import socket
from ipaddress import ip_address

import psutil

from sentinel.domain.entities.network_interface_info import NetworkInterfaceInfo
from sentinel.domain.interfaces.network_collector import NetworkCollector


class PsutilNetworkCollector(NetworkCollector):
    def collect_interfaces(self) -> list[NetworkInterfaceInfo]:
        interfaces: list[NetworkInterfaceInfo] = []
        for name, data in psutil.net_if_addrs().items():
            ip_address_value = ""
            mac_address = ""
            for addr in data:
                if addr.family == socket.AF_INET:
                    ip_address_value = addr.address
                elif addr.family == psutil.AF_LINK:
                    mac_address = addr.address
            if not ip_address_value:
                continue
            gateway = ""
            try:
                gateways = psutil.net_if_stats()
                if name in gateways:
                    gateway = "unknown"
            except Exception:
                gateway = "unknown"
            interfaces.append(
                NetworkInterfaceInfo(
                    name=name,
                    ip_address=ip_address_value,
                    gateway=gateway,
                    dns_servers=self._get_dns_servers(),
                    mac_address=mac_address or "unknown",
                    speed_mbps=1000,
                    packets_sent=0,
                    packets_recv=0,
                    connections=0,
                    open_ports=[],
                )
            )
        return interfaces

    def _get_dns_servers(self) -> list[str]:
        try:
            return [item[1] for item in psutil.net_if_addrs().items() if item]  # placeholder
        except Exception:
            return []
