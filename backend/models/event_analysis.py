"""
Internal data models related to event analysis and theme extraction.
"""

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List


@dataclass
class EventAnalysisResult:
    """
    Represents the result of analyzing an event description and extracting themes.
    """

    event_name: str
    event_description: str
    extracted_themes: List[str] = field(default_factory=list)
    theme_confidence_note: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the event analysis result into a JSON-serializable dictionary.

        Returns:
            Dict[str, Any]: Serialized representation of the event analysis result.
        """
        return asdict(self)
