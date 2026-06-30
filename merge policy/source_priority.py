"""
Source Priority Policy

Defines the priority of every supported source.

Higher number = higher trust.
"""

from utils.source_type import SourceType


class SourcePriority:

    PRIORITY = {

        SourceType.RESUME.value: 100,

        SourceType.GITHUB.value: 90,

        SourceType.CSV.value: 70,

    }

    @classmethod
    def get_priority(
        cls,
        source: str
    ) -> int:

        return cls.PRIORITY.get(
            source,
            0
        )