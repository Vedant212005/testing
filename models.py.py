"""
models.py
----------
Domain data models for the Task Management system.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List
import uuid


@dataclass
class User:
    """Represents a system user."""
    username: str
    email: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))


@dataclass
class Project:
    """A collection of tasks grouped by objective."""
    name: str
    owner: str
    description: str = ""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    tasks: List["Task"] = field(default_factory=list)

    def add_task(self, task: "Task") -> None:
        self.tasks.append(task)


@dataclass
class Task:
    """Unit of work within a project."""
    title: str
    description: str
    owner: str
    status: str = "pending"
    priority: float = 0.0
    created_at: datetime = field(default_factory=datetime.utcnow)
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def mark_done(self) -> None:
        self.status = "completed"

    def _str_(self) -> str:
        return f"[{self.status.upper()}] {self.title} ({self.priority:.2f})"