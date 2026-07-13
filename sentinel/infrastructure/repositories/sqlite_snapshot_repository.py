import sqlite3
from pathlib import Path

from sentinel.domain.entities.system_snapshot import SystemSnapshot
from sentinel.domain.interfaces.snapshot_repository import SnapshotRepository


class SqliteSnapshotRepository(SnapshotRepository):
    def __init__(self, db_path: str | None = None):
        self._db_path = Path(db_path or "data/db/sentinel.db")
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _initialize(self) -> None:
        with sqlite3.connect(self._db_path) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS snapshots (
                    timestamp TEXT NOT NULL,
                    cpu_percent REAL NOT NULL,
                    ram_percent REAL NOT NULL,
                    disk_percent REAL NOT NULL,
                    temperature REAL,
                    network_sent REAL NOT NULL,
                    network_recv REAL NOT NULL,
                    uptime_seconds INTEGER NOT NULL,
                    active_processes INTEGER NOT NULL,
                    active_services INTEGER NOT NULL,
                    username TEXT NOT NULL,
                    os_name TEXT NOT NULL,
                    kernel_version TEXT NOT NULL
                )
                """
            )
            connection.commit()

    def save_snapshot(self, snapshot: SystemSnapshot) -> None:
        with sqlite3.connect(self._db_path) as connection:
            connection.execute(
                """
                INSERT INTO snapshots (
                    timestamp, cpu_percent, ram_percent, disk_percent, temperature,
                    network_sent, network_recv, uptime_seconds, active_processes,
                    active_services, username, os_name, kernel_version
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    snapshot.timestamp.isoformat(),
                    snapshot.cpu_percent,
                    snapshot.ram_percent,
                    snapshot.disk_percent,
                    snapshot.temperature,
                    snapshot.network_sent,
                    snapshot.network_recv,
                    snapshot.uptime_seconds,
                    snapshot.active_processes,
                    snapshot.active_services,
                    snapshot.username,
                    snapshot.os_name,
                    snapshot.kernel_version,
                ),
            )
            connection.commit()

    def get_recent_snapshots(self, limit: int = 20) -> list[SystemSnapshot]:
        with sqlite3.connect(self._db_path) as connection:
            cursor = connection.execute(
                """
                SELECT timestamp, cpu_percent, ram_percent, disk_percent, temperature,
                       network_sent, network_recv, uptime_seconds, active_processes,
                       active_services, username, os_name, kernel_version
                FROM snapshots
                ORDER BY timestamp DESC
                LIMIT ?
                """,
                (limit,),
            )
            rows = cursor.fetchall()

        return [
            SystemSnapshot(
                timestamp=__import__("datetime").datetime.fromisoformat(row[0]),
                cpu_percent=row[1],
                ram_percent=row[2],
                disk_percent=row[3],
                temperature=row[4],
                network_sent=row[5],
                network_recv=row[6],
                uptime_seconds=row[7],
                active_processes=row[8],
                active_services=row[9],
                username=row[10],
                os_name=row[11],
                kernel_version=row[12],
            )
            for row in rows
        ]
