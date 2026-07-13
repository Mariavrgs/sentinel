from sentinel.domain.entities.system_snapshot import SystemSnapshot
from sentinel.domain.interfaces.snapshot_repository import SnapshotRepository
from sentinel.domain.interfaces.system_collector import SystemCollector


class SystemMonitorService:
    def __init__(self, collector: SystemCollector, repository: SnapshotRepository):
        self._collector = collector
        self._repository = repository

    def collect_and_persist(self) -> SystemSnapshot:
        snapshot = self._collector.collect_snapshot()
        self._repository.save_snapshot(snapshot)
        return snapshot
