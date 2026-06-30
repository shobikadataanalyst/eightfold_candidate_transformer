"""
Confidence Calculator

Calculates the confidence score of a merged candidate.

The score is deterministic and based on the
presence of important candidate fields.
"""

from models.candidate import Candidate


class ConfidenceCalculator:
    """
    Calculates an overall confidence score
    for a candidate profile.
    """

    WEIGHTS = {
        "full_name": 20,
        "emails": 20,
        "phones": 20,
        "headline": 10,
        "skills": 20,
        "provenance": 10,
    }

    def calculate(self, candidate: Candidate) -> float:
        """
        Calculate overall confidence.

        Returns
        -------
        float
            Value between 0.0 and 1.0
        """

        score = 0

        if candidate.full_name:
            score += self.WEIGHTS["full_name"]

        if candidate.emails:
            score += self.WEIGHTS["emails"]

        if candidate.phones:
            score += self.WEIGHTS["phones"]

        if candidate.headline:
            score += self.WEIGHTS["headline"]

        if candidate.skills:
            score += self.WEIGHTS["skills"]

        if candidate.provenance:
            score += self.WEIGHTS["provenance"]

        confidence = round(score / 100, 2)

        candidate.overall_confidence = confidence

        return confidence