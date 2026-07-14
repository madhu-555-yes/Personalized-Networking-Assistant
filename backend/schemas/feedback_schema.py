"""
Pydantic schemas related to user feedback.
"""

from typing import Optional

from pydantic import BaseModel, Field


class FeedbackRequest(BaseModel):
    """
    Request payload for user feedback.
    """

    event_name: str = Field(..., description="Event name")
    rating: int = Field(..., ge=1, le=5)
    comments: str = Field(..., description="User comments")
    selected_starter: Optional[str] = None


class FeedbackResponse(BaseModel):
    """
    Response after feedback is stored.
    """

    message: str