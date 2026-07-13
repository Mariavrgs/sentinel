from sentinel.domain.entities.process_info import ProcessInfo
from sentinel.domain.interfaces.process_collector import ProcessCollector
from sentinel.domain.interfaces.process_controller import ProcessController


class ProcessMonitorService:
    def __init__(self, collector: ProcessCollector, controller: ProcessController | None = None):
        self._collector = collector
        self._controller = controller

    def list_processes(self) -> list[ProcessInfo]:
        return self._collector.collect_processes()

    def search_processes(self, query: str) -> list[ProcessInfo]:
        normalized = query.lower().strip()
        if not normalized:
            return self.list_processes()
        return [
            process
            for process in self.list_processes()
            if normalized in process.name.lower()
            or normalized in str(process.pid)
        ]

    def terminate_process(self, pid: int) -> bool:
        if self._controller is None:
            return False
        return self._controller.terminate_process(pid)
