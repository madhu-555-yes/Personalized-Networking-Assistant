"""
Pydantic schemas related to fact checking.
"""

from typing import List

from pydantic import BaseModel, Field


class FactCheckRequest(BaseModel):
    """
    Request payload for fact checking.
    """

    topics: List[str] = Field(
        ..., description="List of topics to verify"
    )


class FactCheckResponse(BaseModel):
    """
    Response for one verified topic.
    """

    topic: str
    status: str
    summary: str
    sources: List[str]