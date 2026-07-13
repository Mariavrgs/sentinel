from abc import ABC, abstractmethod


class ProcessController(ABC):
    @abstractmethod
    def terminate_process(self, pid: int) -> bool:
        raise NotImplementedError
