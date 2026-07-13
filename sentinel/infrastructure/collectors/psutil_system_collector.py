import os
import platform
import time

import psutil

from sentinel.domain.entities.system_snapshot import SystemSnapshot
from sentinel.domain.interfaces.system_collector import SystemCollector


class PsutilSystemCollector(SystemCollector):
    def collect_snapshot(self) -> SystemSnapshot:
        try:
            temperature = None
            temps = psutil.sensors_temperatures()
            if temps:
                for _, entries in temps.items():
                    for entry in entries:
                        if entry.current is not None:
                            temperature = entry.current
                            break
                    if temperature is not None:
                        break
        except Exception:
            temperature = None

        network_sent = 0.0
        network_recv = 0.0
        try:
            net_io = psutil.net_io_counters()
            network_sent = float(net_io.bytes_sent)
            network_recv = float(net_io.bytes_recv)
        except Exception:
            pass

        disk_usage = psutil.disk_usage("/")
        boot_time = psutil.boot_time()
        uptime_seconds = int(time.time() - boot_time)

        return SystemSnapshot(
            timestamp=__import__("datetime").datetime.now(),
            cpu_percent=float(psutil.cpu_percent(interval=None)),
            ram_percent=float(psutil.virtual_memory().percent),
            disk_percent=float(disk_usage.percent),
            temperature=temperature,
            network_sent=network_sent,
            network_recv=network_recv,
            uptime_seconds=uptime_seconds,
            active_processes=len(psutil.pids()),
            active_services=0,
            username=os.getenv("USERNAME", os.getenv("USER", "unknown")),
            os_name=platform.system(),
            kernel_version=platform.release(),
        )
