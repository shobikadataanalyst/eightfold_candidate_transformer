"""
Abstract Normalizer Interface

Defines the contract for all candidate normalizers.
"""

from abc import ABC, abstractmethod

from models.candidate import Candidate


class Normalizer(ABC):
    """
    Base class for all normalization strategies.

    Every normalizer receives a Candidate object,
    modifies only the fields it owns,
    and returns the same Candidate.
    """

    @abstractmethod
    def normalize(self, candidate: Candidate) -> Candidate:
        """
        Normalize one candidate.

        Args:
            candidate:
                Candidate to normalize.

        Returns:
            Normalized Candidate.
        """
        raise NotImplementedError