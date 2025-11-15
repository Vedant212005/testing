"""
config.py
---------
Central configuration loader for the AI-Driven Task Management Platform.

This module handles environment variables, database URIs, ML model paths,
and system constants used across all services.
"""

import os
from pathlib import Path
from typing import Optional
import json
import logging


class Config:
    """Centralized configuration management."""

    ROOT_DIR = Path(_file_).parent
    ENV_FILE = ROOT_DIR / ".env"

    def _init_(self) -> None:
        self._cache = {}
        self.logger = logging.getLogger("Config")
        self.logger.setLevel(logging.INFO)
        if not logging.getLogger().handlers:
            logging.basicConfig(level=logging.INFO)
        self._load_env()

    def _load_env(self) -> None:
        """Load environment variables from .env if present."""
        if self.ENV_FILE.exists():
            self.logger.info("Loading environment variables from .env")
            with open(self.ENV_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    if "=" in line:
                        key, value = line.strip().split("=", 1)
                        os.environ.setdefault(key, value)

    def get(self, key: str, default: Optional[str] = None) -> str:
        """Retrieve a config value with optional caching."""
        if key in self._cache:
            return self._cache[key]
        val = os.getenv(key, default)
        if val is None:
            self.logger.warning("Missing environment variable: %s", key)
        self._cache[key] = val
        return val

    @property
    def DATABASE_URL(self) -> str:
        return self.get("DATABASE_URL", "sqlite:///tasks.db")

    @property
    def MODEL_PATH(self) -> Path:
        return Path(self.get("MODEL_PATH", "models/task_model.pkl"))

    @property
    def SECRET_KEY(self) -> str:
        return self.get("SECRET_KEY", "supersecretkey")

    @property
    def LOG_LEVEL(self) -> str:
        return self.get("LOG_LEVEL", "INFO")

    def dump_to_json(self, path: Path) -> None:
        """Dump current environment snapshot to a JSON file."""
        snapshot = {k: v for k, v in os.environ.items() if k.isupper()}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(snapshot, f, indent=2)
        self.logger.info("Configuration snapshot written to %s", path)


if _name_ == "_main_":
    cfg = Config()
    print("Database:", cfg.DATABASE_URL)
    print("Model path:", cfg.MODEL_PATH)