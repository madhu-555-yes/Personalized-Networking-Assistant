"""
Internal data models related to generated conversation history.
"""

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List


@dataclass
class HistoryRecord:
    """
    Represents one generated conversation result stored in persistent history.
    """

    event_name: str
    event_description: str
    attendee_profile: str
    extracted_themes: List[str]
    generated_conversation_starters: List[str]
    fact_checked_topics: List[Dict[str, Any]] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the history record into a JSON-serializable dictionary.

        Returns:
            Dict[str, Any]: Serialized representation of the history record.
        """
        return asdict(self)
