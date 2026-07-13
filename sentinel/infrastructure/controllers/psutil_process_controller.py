import os
import signal

import psutil

from sentinel.domain.interfaces.process_controller import ProcessController


class PsutilProcessController(ProcessController):
    def terminate_process(self, pid: int) -> bool:
        try:
            process = psutil.Process(pid)
            process.terminate()
            return True
        except (psutil.NoSuchProcess, psutil.AccessDenied, ProcessLookupError, PermissionError):
            return False
