"""
Pydantic schemas related to conversation generation.
"""

from typing import List

from pydantic import BaseModel, Field


class ConversationRequest(BaseModel):
    """
    Request payload for generating conversation starters.
    """

    event_name: str = Field(..., description="Name of the networking event")

    attendee_profile: str = Field(
        ..., description="User profile or interests"
    )

    extracted_themes: List[str] = Field(
        ..., description="Themes extracted from the event"
    )


class ConversationResponse(BaseModel):
    """
    Response containing generated conversation starters.
    """

    event_name: str
    attendee_profile: str
    extracted_themes: List[str]
    conversation_starters: List[str]
    generation_model: str