"""
Service responsible for generating personalized conversation starters.
"""

from typing import List

from transformers import pipeline

from backend.models.conversation import ConversationGenerationResult


class ConversationGenerator:
    """
    Generates personalized networking conversation starters
    based on event themes and attendee profile.
    """

    def __init__(self) -> None:
        self.generator = pipeline(
            "text-generation",
            model="gpt2"
        )

    def generate(
        self,
        event_name: str,
        attendee_profile: str,
        extracted_themes: List[str]
    ) -> ConversationGenerationResult:
        """
        Generate conversation starters using GPT-2.
        """

        prompt = (
            f"Generate five professional networking conversation starters "
            f"for an attendee with profile: {attendee_profile}. "
            f"The event themes are: {', '.join(extracted_themes)}."
        )

        output = self.generator(
            prompt,
            max_new_tokens=120,
            num_return_sequences=1,
            temperature=0.8,
            do_sample=True,
        )[0]["generated_text"]

        starters = []

        for line in output.split("\n"):
            line = line.strip()

            if len(line) > 15 and line not in starters:
                starters.append(line)

        if len(starters) < 5:
            starters.extend(
                [
                    f"What inspired your interest in {theme}?"
                    for theme in extracted_themes[:5]
                ]
            )

        starters = starters[:5]

        return ConversationGenerationResult(
            event_name=event_name,
            attendee_profile=attendee_profile,
            extracted_themes=extracted_themes,
            conversation_starters=starters,
            generation_model="GPT-2"
        )