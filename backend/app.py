"""
Main FastAPI application.
"""

from fastapi import FastAPI

from backend.routes.event_routes import router as event_router
from backend.routes.conversation_routes import router as conversation_router
from backend.routes.fact_check_routes import router as fact_check_router

app = FastAPI(
    title="Personalized Networking Assistant",
    version="1.0.0",
    description="AI-powered networking assistant using FastAPI and Streamlit."
)

app.include_router(event_router)
app.include_router(conversation_router)
app.include_router(fact_check_router)


@app.get("/")
def root():
    return {
        "message": "Personalized Networking Assistant API is running."
    }