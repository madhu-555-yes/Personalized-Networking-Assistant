"""
Internal data models related to fact-checking results.
"""

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List


@dataclass
class FactCheckRecord:
    """
    Represents the result of fact-checking a topic against Wikipedia.
    """

    topic: str
    status: str
    summary: str
    sources: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the fact check record into a JSON-serializable dictionary.

        Returns:
            Dict[str, Any]: Serialized representation of the fact check record.
        """
        return asdict(self)
