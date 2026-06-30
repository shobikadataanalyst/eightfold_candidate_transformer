"""
Provenance Domain Model

Represents where a particular value originated
and how it was extracted.
"""

from dataclasses import dataclass


@dataclass
class Provenance:
    """
    Represents provenance information for a field.

    Attributes:
        field:
            Canonical field name.

        source:
            Source that supplied the value.

        method:
            Extraction method used.
    """

    field: str

    source: str

    method: str