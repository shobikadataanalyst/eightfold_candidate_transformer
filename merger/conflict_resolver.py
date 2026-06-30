"""
Conflict Resolver

Determines which value wins when multiple
sources provide different values.
"""

from typing import Any, Dict, Optional

from utils.source_type import SourceType


class ConflictResolver:
    """
    Resolves conflicting scalar values using
    deterministic source priorities.
    """

    SOURCE_PRIORITY = {
        SourceType.RESUME: 3,
        SourceType.CSV: 2,
        SourceType.GITHUB: 1,
    }

    def choose(
        self,
        values: Dict[SourceType, Optional[Any]]
    ) -> Optional[Any]:
        """
        Choose the best value from multiple sources.

        Args:
            values:
                Dictionary mapping SourceType to value.

        Returns:
            Winning value or None.
        """

        best_value = None
        best_priority = -1

        for source, value in values.items():

            if value is None:
                continue

            priority = self.SOURCE_PRIORITY.get(source, 0)

            if priority > best_priority:
                best_priority = priority
                best_value = value

        return best_value