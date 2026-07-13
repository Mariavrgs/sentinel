import unittest

from sentinel.application.services.process_monitor_service import ProcessMonitorService
from sentinel.domain.entities.process_info import ProcessInfo


class FakeProcessCollector:
    def collect_processes(self):
        return [
            ProcessInfo(
                name="python.exe",
                pid=1234,
                cpu_percent=10.5,
                ram_percent=30.0,
                executable="C:/Python/python.exe",
                company="Python Software Foundation",
                status="running",
                username="tester",
            )
        ]


class FakeProcessController:
    def terminate_process(self, pid: int) -> bool:
        return pid == 1234


class ProcessMonitorServiceTests(unittest.TestCase):
    def test_list_processes_returns_collected_processes(self):
        service = ProcessMonitorService(FakeProcessCollector())

        processes = service.list_processes()

        self.assertEqual(len(processes), 1)
        self.assertEqual(processes[0].name, "python.exe")

    def test_search_processes_filters_by_name(self):
        service = ProcessMonitorService(FakeProcessCollector())

        matches = service.search_processes("python")

        self.assertEqual(len(matches), 1)

    def test_terminate_process_uses_controller(self):
        service = ProcessMonitorService(FakeProcessCollector(), FakeProcessController())

        result = service.terminate_process(1234)

        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
