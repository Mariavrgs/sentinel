import unittest
from datetime import datetime

from sentinel.application.services.system_monitor_service import SystemMonitorService
from sentinel.domain.entities.system_snapshot import SystemSnapshot


class FakeCollector:
    def collect_snapshot(self):
        return SystemSnapshot(
            timestamp=datetime.now(),
            cpu_percent=42.0,
            ram_percent=55.0,
            disk_percent=60.0,
            temperature=72.0,
            network_sent=10.0,
            network_recv=20.0,
            uptime_seconds=3600,
            active_processes=120,
            active_services=15,
            username="tester",
            os_name="Windows",
            kernel_version="10.0",
        )


class FakeRepository:
    def __init__(self):
        self.saved_snapshots = []

    def save_snapshot(self, snapshot):
        self.saved_snapshots.append(snapshot)

    def append_log(self, level, message):
        return None


class SystemMonitorServiceTests(unittest.TestCase):
    def test_collect_and_persist_returns_snapshot(self):
        repository = FakeRepository()
        service = SystemMonitorService(FakeCollector(), repository)

        snapshot = service.collect_and_persist()

        self.assertEqual(snapshot.cpu_percent, 42.0)
        self.assertEqual(len(repository.saved_snapshots), 1)


if __name__ == "__main__":
    unittest.main()
