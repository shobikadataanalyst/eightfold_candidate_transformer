"""
Links Domain Model

Represents all professional profile links associated
with a candidate.
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Links:
    """
    Represents a candidate's professional links.

    Attributes:
        linkedin: LinkedIn profile URL.
        github: GitHub profile URL.
        portfolio: Personal portfolio website.
        other: Additional URLs.
    """

    linkedin: Optional[str] = None

    github: Optional[str] = None

    portfolio: Optional[str] = None

    other: List[str] = field(default_factory=list)