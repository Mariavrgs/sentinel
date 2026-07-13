from sentinel.domain.entities.network_interface_info import NetworkInterfaceInfo
from sentinel.domain.interfaces.network_collector import NetworkCollector


class NetworkMonitorService:
    def __init__(self, collector: NetworkCollector):
        self._collector = collector

    def list_interfaces(self) -> list[NetworkInterfaceInfo]:
        return self._collector.collect_interfaces()

    def search_interfaces(self, query: str) -> list[NetworkInterfaceInfo]:
        normalized = query.lower().strip()
        if not normalized:
            return self.list_interfaces()
        return [
            interface
            for interface in self.list_interfaces()
            if normalized in interface.name.lower()
            or normalized in interface.ip_address.lower()
        ]
