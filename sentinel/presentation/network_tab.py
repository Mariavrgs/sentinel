from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from sentinel.application.services.network_monitor_service import NetworkMonitorService


class NetworkTab(QWidget):
    def __init__(self, service: NetworkMonitorService):
        super().__init__()
        self._service = service
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        layout = QVBoxLayout()
        self.setLayout(layout)
        search_box = QLineEdit()
        search_box.setPlaceholderText("Search interfaces")
        search_box.textChanged.connect(self._handle_search)
        layout.addWidget(search_box)

        self._table = QTableWidget(0, 8)
        self._table.setHorizontalHeaderLabels([
            "Interface",
            "IP",
            "Gateway",
            "DNS",
            "MAC",
            "Speed (Mbps)",
            "Packets Sent",
            "Packets Recv",
        ])
        self._table.setAlternatingRowColors(True)
        layout.addWidget(self._table)

        self._details = QTextEdit()
        self._details.setReadOnly(True)
        self._details.setMaximumHeight(120)
        layout.addWidget(self._details)

    def _handle_search(self, text: str) -> None:
        self._render_rows(self._service.search_interfaces(text))

    def refresh(self) -> None:
        self._render_rows(self._service.list_interfaces())

    def _render_rows(self, interfaces) -> None:
        self._table.setRowCount(len(interfaces))
        for row_index, interface in enumerate(interfaces):
            values = [
                interface.name,
                interface.ip_address,
                interface.gateway,
                self._format_dns_servers(interface.dns_servers),
                interface.mac_address,
                str(interface.speed_mbps),
                str(interface.packets_sent),
                str(interface.packets_recv),
            ]
            for col_index, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self._table.setItem(row_index, col_index, item)

        if interfaces:
            first = interfaces[0]
            self._details.setPlainText(
                f"Primary interface: {first.name}\n"
                f"IP: {first.ip_address} | Gateway: {first.gateway}"
            )
        else:
            self._details.setPlainText("No network interfaces found.")

    def _format_dns_servers(self, dns_servers) -> str:
        if not dns_servers:
            return "-"
        flattened = []
        for item in dns_servers:
            if isinstance(item, list):
                flattened.extend(str(subitem) for subitem in item)
            else:
                flattened.append(str(item))
        return ", ".join(flattened) if flattened else "-"
