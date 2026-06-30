"""
Experience Domain Model

Represents one professional work experience
of a candidate.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Experience:
    """
    Represents one employment record.

    Attributes:
        company:
            Company name.

        title:
            Job title.

        start:
            Employment start date in YYYY-MM format.

        end:
            Employment end date in YYYY-MM format.
            None indicates the candidate is currently employed.

        summary:
            Short description of responsibilities.
    """

    company: Optional[str] = None

    title: Optional[str] = None

    start: Optional[str] = None

    end: Optional[str] = None

    summary: Optional[str] = None