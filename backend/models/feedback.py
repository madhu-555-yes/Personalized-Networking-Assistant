"""
Internal data models related to user feedback persistence.
"""

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, Optional


@dataclass
class FeedbackRecord:
    """
    Represents one user feedback entry stored in persistent feedback history.
    """

    event_name: str
    rating: int
    comments: str
    selected_starter: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the feedback record into a JSON-serializable dictionary.

        Returns:
            Dict[str, Any]: Serialized representation of the feedback record.
        """
        return asdict(self)
