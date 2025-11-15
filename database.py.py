"""
database.py
------------
Lightweight SQLite wrapper simulating ORM-style CRUD operations.

In production, this would be replaced with SQLAlchemy or an async DB engine.
"""

import sqlite3
from typing import List, Tuple, Dict, Any
import logging
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path("tasks.db")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("Database")


class Database:
    """Simple database abstraction layer."""

    def _init_(self, db_path: Path = DB_PATH) -> None:
        self.db_path = db_path
        self._init_schema()

    @contextmanager
    def connect(self):
        conn = sqlite3.connect(self.db_path)
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_schema(self) -> None:
        """Initialize tables if they don't exist."""
        with self.connect() as conn:
            c = conn.cursor()
            c.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    status TEXT DEFAULT 'pending',
                    priority REAL DEFAULT 0.0,
                    owner TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.commit()
        logger.info("Database initialized at %s", self.db_path)

    def insert_task(self, title: str, description: str, owner: str) -> int:
        with self.connect() as conn:
            c = conn.cursor()
            c.execute(
                "INSERT INTO tasks (title, description, owner) VALUES (?, ?, ?)",
                (title, description, owner),
            )
            return c.lastrowid

    def list_tasks(self) -> List[Tuple]:
        with self.connect() as conn:
            return conn.cursor().execute("SELECT * FROM tasks").fetchall()

    def update_priority(self, task_id: int, score: float) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE tasks SET priority = ? WHERE id = ?", (score, task_id)
            )

    def update_status(self, task_id: int, status: str) -> None:
        with self.connect() as conn:
            conn.execute(
                "UPDATE tasks SET status = ? WHERE id = ?", (status, task_id)
            )

    def delete_task(self, task_id: int) -> None:
        with self.connect() as conn:
            conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    def to_dicts(self) -> List[Dict[str, Any]]:
        cols = ["id", "title", "description", "status", "priority", "owner", "created_at"]
        return [dict(zip(cols, row)) for row in self.list_tasks()]


if _name_ == "_main_":
    db = Database()
    db.insert_task("Write Docs", "Prepare README.md", "vaibhav")
    print(db.to_dicts())