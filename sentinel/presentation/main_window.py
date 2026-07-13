from __future__ import annotations

from datetime import datetime
from typing import Callable

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QApplication,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from sentinel.application.services.network_monitor_service import NetworkMonitorService
from sentinel.application.services.process_monitor_service import ProcessMonitorService
from sentinel.application.services.system_monitor_service import SystemMonitorService
from sentinel.infrastructure.collectors.psutil_network_collector import PsutilNetworkCollector
from sentinel.infrastructure.collectors.psutil_process_collector import PsutilProcessCollector
from sentinel.infrastructure.collectors.psutil_system_collector import PsutilSystemCollector
from sentinel.infrastructure.controllers.psutil_process_controller import PsutilProcessController
from sentinel.infrastructure.repositories.sqlite_snapshot_repository import SqliteSnapshotRepository
from sentinel.presentation.network_tab import NetworkTab
from sentinel.presentation.process_tab import ProcessTab


class MainWindow(QMainWindow):
    def __init__(
        self,
        service: SystemMonitorService,
        process_service: ProcessMonitorService,
        network_service: NetworkMonitorService,
    ):
        super().__init__()
        self._service = service
        self._process_service = process_service
        self._network_service = network_service
        self.setWindowTitle("Sentinel - SOC Dashboard")
        self.resize(1400, 860)
        self._build_ui()
        self._setup_timer()

    def _build_ui(self) -> None:
        container = QWidget(self)
        self.setCentralWidget(container)

        root_layout = QVBoxLayout(container)
        root_layout.setContentsMargins(20, 20, 20, 20)
        root_layout.setSpacing(16)

        title = QLabel("Sentinel")
        title.setStyleSheet("font-size: 24px; font-weight: 600; color: #7dd3fc;")
        root_layout.addWidget(title)

        subtitle = QLabel("Personal Security Operations Center")
        subtitle.setStyleSheet("font-size: 12px; color: #94a3b8;")
        root_layout.addWidget(subtitle)

        metrics_layout = QHBoxLayout()
        metrics_layout.setSpacing(12)
        self._cards: dict[str, QLabel] = {}

        for key, label in [
            ("cpu", "CPU"),
            ("ram", "RAM"),
            ("disk", "Disk"),
            ("uptime", "Uptime"),
        ]:
            card = QGroupBox(label)
            card.setStyleSheet(
                "QGroupBox { border: 1px solid #1f2937; border-radius: 10px; padding-top: 10px; color: #e2e8f0; }"
            )
            card_layout = QVBoxLayout(card)
            value_label = QLabel("--")
            value_label.setStyleSheet("font-size: 28px; font-weight: 700; color: #f8fafc;")
            card_layout.addWidget(value_label)
            metrics_layout.addWidget(card)
            self._cards[key] = value_label

        root_layout.addLayout(metrics_layout)

        details_group = QGroupBox("System Overview")
        details_group.setStyleSheet(
            "QGroupBox { border: 1px solid #1f2937; border-radius: 10px; padding-top: 10px; color: #e2e8f0; }"
        )
        details_layout = QFormLayout(details_group)
        self._details: dict[str, QLabel] = {}
        for key, title in [
            ("username", "User"),
            ("os", "OS"),
            ("kernel", "Kernel"),
            ("processes", "Processes"),
        ]:
            label = QLabel("--")
            label.setStyleSheet("color: #cbd5e1;")
            details_layout.addRow(title, label)
            self._details[key] = label

        root_layout.addWidget(details_group)

        tabs = QTabWidget(self)
        dashboard_widget = QWidget(self)
        dashboard_layout = QVBoxLayout(dashboard_widget)
        dashboard_layout.addLayout(metrics_layout)
        dashboard_layout.addWidget(details_group)
        tabs.addTab(dashboard_widget, "Dashboard")
        tabs.addTab(ProcessTab(self._process_service), "Processes")
        tabs.addTab(NetworkTab(self._network_service), "Network")
        root_layout.addWidget(tabs)
        self._refresh_data()

    def _setup_timer(self) -> None:
        self._timer = QTimer(self)
        self._timer.setInterval(2000)
        self._timer.timeout.connect(self._refresh_data)
        self._timer.start()

    def _refresh_data(self) -> None:
        snapshot = self._service.collect_and_persist()
        self._cards["cpu"].setText(f"{snapshot.cpu_percent:.1f}%")
        self._cards["ram"].setText(f"{snapshot.ram_percent:.1f}%")
        self._cards["disk"].setText(f"{snapshot.disk_percent:.1f}%")
        self._cards["uptime"].setText(self._format_uptime(snapshot.uptime_seconds))
        self._details["username"].setText(snapshot.username)
        self._details["os"].setText(snapshot.os_name)
        self._details["kernel"].setText(snapshot.kernel_version)
        self._details["processes"].setText(str(snapshot.active_processes))

    def _format_uptime(self, seconds: int) -> str:
        hours, remainder = divmod(seconds, 3600)
        minutes, _ = divmod(remainder, 60)
        return f"{int(hours)}h {int(minutes)}m"


def create_app() -> QApplication:
    app = QApplication.instance() or QApplication([])
    app.setStyle("Fusion")
    app.setStyleSheet(
        """
        QWidget { background-color: #020617; color: #e2e8f0; }
        QGroupBox { background-color: #0f172a; }
        QLabel { background: transparent; }
        """
    )
    return app


def run() -> None:
    app = create_app()
    repository = SqliteSnapshotRepository("data/db/sentinel.db")
    collector = PsutilSystemCollector()
    process_collector = PsutilProcessCollector()
    process_controller = PsutilProcessController()
    network_collector = PsutilNetworkCollector()
    service = SystemMonitorService(collector, repository)
    process_service = ProcessMonitorService(process_collector, process_controller)
    network_service = NetworkMonitorService(network_collector)
    window = MainWindow(service, process_service, network_service)
    window.show()
    app.exec()
