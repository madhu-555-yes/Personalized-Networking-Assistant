"""
Routes for conversation generation.
"""

from fastapi import APIRouter

from backend.schemas.conversation_schema import (
    ConversationRequest,
    ConversationResponse,
)
from backend.services.conversation_generator import ConversationGenerator

router = APIRouter(prefix="/conversation", tags=["Conversation"])

generator = ConversationGenerator()


@router.post("/generate", response_model=ConversationResponse)
def generate_conversation(request: ConversationRequest):
    """
    Generate personalized conversation starters.
    """

    result = generator.generate(
        event_name=request.event_name,
        attendee_profile=request.attendee_profile,
        extracted_themes=request.extracted_themes,
    )

    return ConversationResponse(
        event_name=result.event_name,
        attendee_profile=result.attendee_profile,
        extracted_themes=result.extracted_themes,
        conversation_starters=result.conversation_starters,
        generation_model=result.generation_model,
    )