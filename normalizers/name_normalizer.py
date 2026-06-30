"""
Name Normalizer

Normalizes candidate names into a consistent format.
"""

import re

from models.candidate import Candidate
from normalizers.normalizer import Normalizer


class NameNormalizer(Normalizer):
    """
    Normalizes candidate names.

    Responsibilities:
        - Remove leading/trailing spaces
        - Collapse multiple spaces
        - Normalize capitalization
        - Preserve initials
    """

    def normalize(self, candidate: Candidate) -> Candidate:
        """
        Normalize candidate full name.
        """

        if not candidate.full_name:
            return candidate

        name = candidate.full_name.strip()

        # Replace multiple spaces with one
        name = re.sub(r"\s+", " ", name)

        words = []

        for word in name.split():

            # Preserve initials like M N K
            if len(word) == 1:
                words.append(word.upper())
            else:
                words.append(word.capitalize())

        candidate.full_name = " ".join(words)

        return candidate