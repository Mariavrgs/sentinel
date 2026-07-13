from abc import ABC, abstractmethod

from sentinel.domain.entities.system_snapshot import SystemSnapshot


class SnapshotRepository(ABC):
    @abstractmethod
    def save_snapshot(self, snapshot: SystemSnapshot) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_recent_snapshots(self, limit: int = 20) -> list[SystemSnapshot]:
        raise NotImplementedError
