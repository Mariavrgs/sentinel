from abc import ABC, abstractmethod

from sentinel.domain.entities.system_snapshot import SystemSnapshot


class SystemCollector(ABC):
    @abstractmethod
    def collect_snapshot(self) -> SystemSnapshot:
        raise NotImplementedError
