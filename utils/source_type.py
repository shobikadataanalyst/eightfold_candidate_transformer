"""
Source Type Enumeration

Defines all supported candidate data sources.
"""

from enum import Enum


class SourceType(Enum):
    """
    Supported candidate data sources.
    """

    CSV = "CSV"

    RESUME = "Resume"

    GITHUB = "GitHub"