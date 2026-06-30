"""
Abstract Parser Interface

Provides a reusable parser workflow for all parser
implementations.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from models.candidate import Candidate
from models.source_record import SourceRecord
from utils.source_type import SourceType


class Parser(ABC):
    """
    Base class for every parser.

    Implements the common parsing workflow while
    allowing subclasses to implement only the
    extraction logic.
    """

    def parse(self, source: Path) -> SourceRecord:
        """
        Parse one input source into a SourceRecord.
        """

        try:
            self._validate_file(source)

            candidate = self._extract_candidate(source)

            return SourceRecord(
                source=self.source_type,
                candidate=candidate,
                success=True,
                errors=[]
            )

        except Exception as exception:

            return SourceRecord(
                source=self.source_type,
                candidate=Candidate(),
                success=False,
                errors=[str(exception)]
            )

    @property
    @abstractmethod
    def source_type(self) -> SourceType:
        """
        Returns the parser's source type.
        """
        raise NotImplementedError

    @abstractmethod
    def _extract_candidate(self, source: Path) -> Candidate:
        """
        Extract candidate information from one source.
        """
        raise NotImplementedError

    def _validate_file(self, source: Path) -> None:
        """
        Validate input file before parsing.
        """

        if not source.exists():
            raise FileNotFoundError(
                f"Input file not found: {source}"
            )

        if not source.is_file():
            raise ValueError(
                f"Expected a file but received: {source}"
            )