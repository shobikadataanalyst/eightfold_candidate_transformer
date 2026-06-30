"""
Education Domain Model

Represents one educational qualification
of a candidate.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Education:
    """
    Represents one education record.

    Attributes:
        institution:
            Name of the educational institution.

        degree:
            Degree obtained.

        field:
            Major or specialization.

        end_year:
            Graduation year.
    """

    institution: Optional[str] = None

    degree: Optional[str] = None

    field: Optional[str] = None

    end_year: Optional[int] = None