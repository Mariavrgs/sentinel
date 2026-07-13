from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from sentinel.application.services.process_monitor_service import ProcessMonitorService


class ProcessTab(QWidget):
    def __init__(self, service: ProcessMonitorService):
        super().__init__()
        self._service = service
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        layout = QVBoxLayout()
        self.setLayout(layout)
        search_box = QLineEdit()
        search_box.setPlaceholderText("Search processes")
        search_box.textChanged.connect(self._handle_search)
        layout.addWidget(search_box)

        actions_row = QHBoxLayout()
        self._terminate_button = QPushButton("Terminate selected")
        self._terminate_button.clicked.connect(self._terminate_selected)
        actions_row.addWidget(self._terminate_button)
        layout.addLayout(actions_row)

        self._table = QTableWidget(0, 8)
        self._table.setHorizontalHeaderLabels([
            "Name",
            "PID",
            "CPU %",
            "RAM %",
            "Executable",
            "Company",
            "Status",
            "User",
        ])
        self._table.setAlternatingRowColors(True)
        self._table.setColumnWidth(4, 250)
        self._table.setColumnWidth(5, 220)
        self._table.setSelectionBehavior(QTableWidget.SelectRows)
        self._table.setSelectionMode(QTableWidget.SingleSelection)
        layout.addWidget(self._table)

        self._details = QTextEdit()
        self._details.setReadOnly(True)
        self._details.setMaximumHeight(120)
        layout.addWidget(self._details)

    def _handle_search(self, text: str) -> None:
        self._render_rows(self._service.search_processes(text))

    def refresh(self) -> None:
        self._render_rows(self._service.list_processes())

    def _terminate_selected(self) -> None:
        selected = self._table.selectedItems()
        if not selected:
            return
        pid_text = self._table.item(selected[0].row(), 1).text()
        try:
            pid = int(pid_text)
        except ValueError:
            return
        success = self._service.terminate_process(pid)
        if success:
            self._details.setPlainText(f"Termination requested for PID {pid}.")
            self.refresh()
        else:
            self._details.setPlainText(f"Unable to terminate PID {pid}.")

    def _render_rows(self, processes) -> None:
        self._table.setRowCount(len(processes))
        for row_index, process in enumerate(processes):
            values = [
                process.name,
                str(process.pid),
                f"{process.cpu_percent:.1f}",
                f"{process.ram_percent:.1f}",
                process.executable,
                process.company,
                process.status,
                process.username,
            ]
            for col_index, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self._table.setItem(row_index, col_index, item)

        if processes:
            first = processes[0]
            self._details.setPlainText(
                f"Most active process: {first.name} (PID {first.pid})\n"
                f"CPU: {first.cpu_percent:.1f}% | RAM: {first.ram_percent:.1f}%"
            )
        else:
            self._details.setPlainText("No process data available.")
