"""
Utility functions for Wikipedia-based fact checking.
"""

from typing import List

import wikipediaapi

from backend.models.fact_check import FactCheckRecord

wiki = wikipediaapi.Wikipedia(
    language="en",
    user_agent="PersonalizedNetworkingAssistant/1.0"
)


def fact_check_topic(topic: str) -> FactCheckRecord:
    """
    Verify a topic using Wikipedia and return a fact-check record.
    """
    page = wiki.page(topic)

    if page.exists():
        return FactCheckRecord(
            topic=topic,
            status="Verified",
            summary=page.summary[:500],
            sources=[page.fullurl],
        )

    return FactCheckRecord(
        topic=topic,
        status="Not Found",
        summary="No matching Wikipedia article found.",
        sources=[],
    )


def fact_check_multiple(topics: List[str]) -> List[FactCheckRecord]:
    """
    Fact-check multiple topics.
    """
    return [fact_check_topic(topic) for topic in topics]