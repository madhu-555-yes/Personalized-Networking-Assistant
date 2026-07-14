"""
Utility functions for storing and retrieving user feedback.
"""

import json
from pathlib import Path
from typing import List

from backend.models.feedback import FeedbackRecord

DATA_DIR = Path("data")
FEEDBACK_FILE = DATA_DIR / "feedback.json"


def _ensure_feedback_file() -> None:
    """
    Create the feedback file if it does not already exist.
    """
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not FEEDBACK_FILE.exists():
        FEEDBACK_FILE.write_text("[]", encoding="utf-8")


def save_feedback(record: FeedbackRecord) -> None:
    """
    Save a feedback record to feedback.json.
    """
    _ensure_feedback_file()

    with open(FEEDBACK_FILE, "r", encoding="utf-8") as file:
        feedback = json.load(file)

    feedback.append(record.to_dict())

    with open(FEEDBACK_FILE, "w", encoding="utf-8") as file:
        json.dump(feedback, file, indent=4)


def load_feedback() -> List[dict]:
    """
    Load all stored feedback records.
    """
    _ensure_feedback_file()

    with open(FEEDBACK_FILE, "r", encoding="utf-8") as file:
        return json.load(file)