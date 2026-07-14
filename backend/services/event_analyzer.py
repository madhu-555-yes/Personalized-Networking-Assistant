"""
Service responsible for analyzing networking events
and extracting meaningful themes.
"""

from typing import List

from transformers import pipeline

from backend.models.event_analysis import EventAnalysisResult


class EventAnalyzer:
    """
    Uses a zero-shot classification model to identify
    important themes from an event description.
    """

    def __init__(self) -> None:
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )

        self.candidate_labels = [
            "Artificial Intelligence",
            "Machine Learning",
            "Data Science",
            "Cloud Computing",
            "Cybersecurity",
            "Software Development",
            "Networking",
            "Entrepreneurship",
            "Research",
            "Innovation"
        ]

    def analyze(
        self,
        event_name: str,
        event_description: str
    ):
        result = self.classifier(
            event_description,
            self.candidate_labels,
            multi_label=True
        )

        themes: List[str] = []

        for label, score in zip(result["labels"], result["scores"]):
            if score >= 0.40:
                themes.append(label)

        if not themes:
            themes = result["labels"][:3]

        return EventAnalysisResult(
            event_name=event_name,
            event_description=event_description,
            extracted_themes=themes,
            theme_confidence_note="Themes extracted using a zero-shot transformer model."
        )