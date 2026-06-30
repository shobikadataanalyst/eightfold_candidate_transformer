"""
Application Settings

Contains configurable business rules used
throughout the application.
"""

from utils.source_type import SourceType


class Settings:
    """
    Centralized application configuration.
    """

    # -----------------------------
    # Source Priorities
    # -----------------------------

    SOURCE_PRIORITY = {

        SourceType.RESUME: 100,

        SourceType.CSV: 80,

        SourceType.GITHUB: 60

    }

    # -----------------------------
    # Confidence Weights
    # -----------------------------

    SOURCE_WEIGHT = {

        SourceType.RESUME: 0.60,

        SourceType.CSV: 0.30,

        SourceType.GITHUB: 0.20

    }

    # -----------------------------
    # Output Projection
    # -----------------------------

    OUTPUT_FIELDS = [

        "full_name",

        "emails",

        "phones",

        "skills",

        "headline",

        "location",

        "experience",

        "education"

    ]

    # -----------------------------
    # Future Feature Flags
    # -----------------------------

    ENABLE_GITHUB = True

    ENABLE_RESUME = True

    ENABLE_CSV = True