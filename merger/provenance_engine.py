"""
Provenance Engine

Collects provenance information from
multiple candidate records.
"""

from typing import List

from models.candidate import Candidate
from models.provenance import Provenance


class ProvenanceEngine:
    """
    Merges provenance records from
    multiple candidates.
    """

    def merge(
        self,
        candidates: List[Candidate]
    ) -> List[Provenance]:
        """
        Merge provenance records.

        Args:
            candidates:
                Candidate records.

        Returns:
            Combined provenance list.
        """

        merged = []

        seen = set()

        for candidate in candidates:

            for record in candidate.provenance:

                key = (

                    record.field,

                    record.source,

                    record.method

                )

                if key not in seen:

                    seen.add(key)

                    merged.append(record)

        return merged