"""
Skill Domain Model

Represents a normalized candidate skill together with
its confidence score and provenance information.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Skill:
    """
    Represents one normalized skill.

    Attributes:
        name:
            Canonical skill name.

        confidence:
            Deterministic confidence score
            between 0.0 and 1.0.

        sources:
            Source names that contributed
            this skill.
    """

    name: str

    confidence: float = 0.0

    sources: List[str] = field(default_factory=list)