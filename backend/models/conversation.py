"""
Internal data models related to conversation starter generation.
"""

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List


@dataclass
class ConversationGenerationResult:
    """
    Represents generated conversation starters tailored to an event and attendee profile.
    """

    event_name: str
    attendee_profile: str
    extracted_themes: List[str] = field(default_factory=list)
    conversation_starters: List[str] = field(default_factory=list)
    generation_model: str = "gpt2"

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the conversation generation result into a JSON-serializable dictionary.

        Returns:
            Dict[str, Any]: Serialized representation of the conversation generation result.
        """
        return asdict(self)
