"""
Utility functions for storing and retrieving conversation history.
"""

import json
from pathlib import Path
from typing import List

from backend.models.history import HistoryRecord

DATA_DIR = Path("data")
HISTORY_FILE = DATA_DIR / "history.json"


def _ensure_history_file() -> None:
    """
    Create the history file if it does not already exist.
    """
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not HISTORY_FILE.exists():
        HISTORY_FILE.write_text("[]", encoding="utf-8")


def save_history(record: HistoryRecord) -> None:
    """
    Save a history record to history.json.
    """
    _ensure_history_file()

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        history = json.load(file)

    history.append(record.to_dict())

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def load_history() -> List[dict]:
    """
    Load all stored history records.
    """
    _ensure_history_file()

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)