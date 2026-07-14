"""
Pydantic schemas related to conversation history.
"""

from typing import Any, Dict, List

from pydantic import BaseModel


class HistoryResponse(BaseModel):
    """
    Represents one stored conversation history record.
    """

    event_name: str
    event_description: str
    attendee_profile: str
    extracted_themes: List[str]
    generated_conversation_starters: List[str]
    fact_checked_topics: List[Dict[str, Any]]
    created_at: str