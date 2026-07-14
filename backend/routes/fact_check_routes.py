"""
Routes for fact checking.
"""

from fastapi import APIRouter

from backend.services.fact_checker import FactChecker

router = APIRouter(prefix="/fact-check", tags=["Fact Check"])

checker = FactChecker()


@router.post("/")
def fact_check(topics: list[str]):
    """
    Verify topics using Wikipedia.
    """
    results = checker.verify(topics)

    return [record.to_dict() for record in results]