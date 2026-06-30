"""
Confidence Engine

Calculates deterministic confidence scores
for merged candidate data.
"""

from collections import Counter
from typing import List

from utils.source_type import SourceType


class ConfidenceEngine:
    """
    Calculates confidence scores for merged values.
    """

    SOURCE_WEIGHT = {
        SourceType.RESUME: 0.60,
        SourceType.CSV: 0.30,
        SourceType.GITHUB: 0.20,
    }

    def calculate(
        self,
        winning_source: SourceType,
        values: List[str]
    ) -> float:
        """
        Calculate confidence for one merged field.

        Args:
            winning_source:
                Source that provided the winning value.

            values:
                Values from all sources.

        Returns:
            Deterministic confidence score.
        """

        base = self.SOURCE_WEIGHT.get(
            winning_source,
            0.0
        )

        agreement = self._agreement_bonus(values)

        confidence = base + agreement

        return min(confidence, 1.0)

    def _agreement_bonus(
        self,
        values: List[str]
    ) -> float:
        """
        Calculate bonus for agreeing sources.
        """

        cleaned = [

            value

            for value in values

            if value is not None

        ]

        if len(cleaned) <= 1:
            return 0.0

        counts = Counter(cleaned)

        highest = max(counts.values())

        if highest >= 3:
            return 0.40

        if highest == 2:
            return 0.20

        return 0.0