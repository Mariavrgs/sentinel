from abc import ABC, abstractmethod

from sentinel.domain.entities.network_interface_info import NetworkInterfaceInfo


class NetworkCollector(ABC):
    @abstractmethod
    def collect_interfaces(self) -> list[NetworkInterfaceInfo]:
        raise NotImplementedError
