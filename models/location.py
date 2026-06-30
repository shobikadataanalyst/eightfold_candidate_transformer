"""
Location Domain Model

Represents the geographical location of a candidate
in the canonical profile.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Location:
    """
    Represents a candidate's location.

    Attributes:
        city: Candidate's city.
        region: State or region.
        country: ISO-3166 Alpha-2 country code.
    """

    city: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None