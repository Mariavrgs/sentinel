import os
import psutil

from sentinel.domain.entities.process_info import ProcessInfo
from sentinel.domain.interfaces.process_collector import ProcessCollector


class PsutilProcessCollector(ProcessCollector):
    def collect_processes(self) -> list[ProcessInfo]:
        processes: list[ProcessInfo] = []
        for proc in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent", "exe", "username", "status"]):
            try:
                proc_info = proc.info
                executable = proc_info.get("exe") or ""
                company = ""
                if executable:
                    try:
                        company = proc.exe()
                    except Exception:
                        company = ""
                processes.append(
                    ProcessInfo(
                        name=proc_info.get("name") or "",
                        pid=int(proc_info.get("pid") or 0),
                        cpu_percent=float(proc_info.get("cpu_percent") or 0.0),
                        ram_percent=float(proc_info.get("memory_percent") or 0.0),
                        executable=executable,
                        company=company,
                        status=str(proc_info.get("status") or "unknown"),
                        username=str(proc_info.get("username") or "unknown"),
                    )
                )
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue
        return sorted(processes, key=lambda item: item.cpu_percent, reverse=True)
