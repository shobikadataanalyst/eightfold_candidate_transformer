"""
Source Record Domain Model

Represents the output of a parser before
records are merged into the canonical profile.
"""

from dataclasses import dataclass, field
from typing import List

from models.candidate import Candidate


@dataclass
class SourceRecord:
    """
    Represents one parsed source.

    Attributes:
        source:
            Name of the source.

        candidate:
            Parsed candidate data.

        success:
            Whether parsing succeeded.

        errors:
            Parsing errors encountered.
    """

    source: str

    candidate: Candidate

    success: bool = True

    errors: List[str] = field(default_factory=list)