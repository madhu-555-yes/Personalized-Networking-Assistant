"""
Routes for event analysis.
"""

from fastapi import APIRouter

from backend.schemas.event_schema import (
    EventAnalysisRequest,
    EventAnalysisResponse,
)
from backend.services.event_analyzer import EventAnalyzer

router = APIRouter(prefix="/event", tags=["Event Analysis"])

analyzer = EventAnalyzer()


@router.post("/analyze", response_model=EventAnalysisResponse)
def analyze_event(request: EventAnalysisRequest):
    """
    Analyze an event description.
    """

    result = analyzer.analyze(
        event_name=request.event_name,
        event_description=request.event_description,
    )

    return EventAnalysisResponse(
        event_name=result.event_name,
        extracted_themes=result.extracted_themes,
        theme_confidence_note=result.theme_confidence_note,
    )