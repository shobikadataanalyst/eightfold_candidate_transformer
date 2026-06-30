"""
CSV Parser

Reads recruiter CSV exports and converts each row
into a SourceRecord.
"""

import csv
from pathlib import Path
from typing import List

from models.candidate import Candidate
from models.provenance import Provenance
from models.source_record import SourceRecord
from parsers.parser import Parser
from utils.source_type import SourceType


class CSVParser(Parser):
    """
    Parses recruiter CSV exports.
    """

    @property
    def source_type(self) -> SourceType:
        return SourceType.CSV

    def parse(self, source: Path) -> List[SourceRecord]:
        """
        Parse every CSV row.
        """

        self._validate_file(source)

        records: List[SourceRecord] = []

        with source.open(
            mode="r",
            encoding="utf-8"
        ) as csv_file:

            reader = csv.DictReader(csv_file)

            for row in reader:

                try:

                    candidate = self._extract_candidate(row)

                    records.append(

                        SourceRecord(
                            source=self.source_type,
                            candidate=candidate,
                            success=True
                        )

                    )

                except Exception as exception:

                    records.append(

                        SourceRecord(
                            source=self.source_type,
                            candidate=Candidate(),
                            success=False,
                            errors=[str(exception)]
                        )

                    )

        return records

    def _extract_candidate(
        self,
        row: dict
    ) -> Candidate:
        """
        Convert one CSV row into Candidate.
        """

        candidate = Candidate()

        candidate.full_name = row.get("name")

        candidate.add_email(
            row.get("email", "")
        )

        candidate.add_phone(
            row.get("phone", "")
        )

        candidate.headline = row.get("title")

        candidate.add_provenance(

            Provenance(

                field="full_name",

                source=self.source_type.value,

                method="CSV Column"

            )

        )

        return candidate