"""
Pydantic schemas related to event analysis requests and responses.
"""

from typing import List

from pydantic import BaseModel, Field


class EventAnalysisRequest(BaseModel):
    """
    Request payload for analyzing an event description.
    """

    event_name: str = Field(..., description="Name of the networking event")
    event_description: str = Field(
        ..., description="Detailed description of the networking event"
    )


class EventAnalysisResponse(BaseModel):
    """
    Response returned after event theme extraction.
    """

    event_name: str
    extracted_themes: List[str]
    theme_confidence_note: str