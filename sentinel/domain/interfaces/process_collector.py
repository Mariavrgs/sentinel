from abc import ABC, abstractmethod

from sentinel.domain.entities.process_info import ProcessInfo


class ProcessCollector(ABC):
    @abstractmethod
    def collect_processes(self) -> list[ProcessInfo]:
        raise NotImplementedError
