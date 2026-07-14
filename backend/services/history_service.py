"""
Service responsible for storing conversation history.
"""

import json
from pathlib import Path

from backend.models.history import HistoryRecord


class HistoryService:
    """
    Saves generated conversations into data/history.json
    """

    def __init__(self):

        self.file_path = Path("data/history.json")

        self.file_path.parent.mkdir(exist_ok=True)

        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def save_history(self, history: HistoryRecord):

        with open(self.file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        records.append(history.model_dump())

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

    def get_history(self):

        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)