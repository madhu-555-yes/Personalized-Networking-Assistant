"""
Service responsible for storing user feedback.
"""

import json
from pathlib import Path

from backend.models.feedback import FeedbackRecord


class FeedbackService:
    """
    Saves feedback into data/feedback.json
    """

    def __init__(self):

        self.file_path = Path("data/feedback.json")

        self.file_path.parent.mkdir(exist_ok=True)

        if not self.file_path.exists():
            self.file_path.write_text("[]", encoding="utf-8")

    def save_feedback(self, feedback: FeedbackRecord):

        with open(self.file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        records.append(feedback.model_dump())

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)