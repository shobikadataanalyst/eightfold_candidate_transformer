"""
Phone Normalizer

Normalizes candidate phone numbers into a
consistent representation.
"""

import re

from models.candidate import Candidate
from normalizers.normalizer import Normalizer


class PhoneNormalizer(Normalizer):
    """
    Normalizes candidate phone numbers.
    """

    def normalize(self, candidate: Candidate) -> Candidate:
        """
        Normalize all phone numbers.
        """

        normalized = []

        seen = set()

        for phone in candidate.phones:

            if not phone:
                continue

            phone = phone.strip()

            has_plus = phone.startswith("+")

            digits = re.sub(r"\D", "", phone)

            if has_plus:
                cleaned = "+" + digits
            else:
                cleaned = digits

            if cleaned and cleaned not in seen:

                seen.add(cleaned)

                normalized.append(cleaned)

        candidate.phones = normalized

        return candidate