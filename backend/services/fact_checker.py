"""
Service responsible for fact-checking extracted themes.
"""

from typing import List

from backend.models.fact_check import FactCheckRecord
from backend.utils.wikipedia_helper import fact_check_multiple


class FactChecker:
    """
    Performs Wikipedia-based fact checking.
    """

    def verify(self, topics: List[str]) -> List[FactCheckRecord]:
        """
        Verify all supplied topics.
        """
        return fact_check_multiple(topics)