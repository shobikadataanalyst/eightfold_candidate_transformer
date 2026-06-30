"""
Email Normalizer

Normalizes candidate email addresses.
"""

from models.candidate import Candidate
from normalizers.normalizer import Normalizer


class EmailNormalizer(Normalizer):
    """
    Normalizes candidate email addresses.
    """

    def normalize(self, candidate: Candidate) -> Candidate:
        """
        Normalize all email addresses.
        """

        normalized = []

        seen = set()

        for email in candidate.emails:

            if not email:
                continue

            cleaned = email.strip().lower()

            if cleaned not in seen:

                seen.add(cleaned)

                normalized.append(cleaned)

        candidate.emails = normalized

        return candidate