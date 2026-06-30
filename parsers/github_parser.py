"""
GitHub Parser

Parses GitHub JSON exports into Candidate objects.
"""

import json
from pathlib import Path
from typing import List

from models.candidate import Candidate
from models.links import Links
from models.provenance import Provenance
from models.skill import Skill
from models.source_record import SourceRecord
from parsers.parser import Parser
from utils.source_type import SourceType


class GitHubParser(Parser):
    """
    Parses GitHub JSON exports.
    """

    @property
    def source_type(self) -> SourceType:
        return SourceType.GITHUB

    def parse(
        self,
        source: Path
    ) -> List[SourceRecord]:

        self._validate_file(source)

        with source.open(
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        candidate = self._extract_candidate(data)

        return [

            SourceRecord(

                source=self.source_type,

                candidate=candidate,

                success=True

            )

        ]

    def _extract_candidate(
        self,
        data: dict
    ) -> Candidate:

        candidate = Candidate()

        candidate.full_name = data.get("name")

        if candidate.full_name:

            candidate.add_provenance(

                Provenance(

                    field="full_name",

                    source=self.source_type.value,

                    method="JSON"

                )

            )

        email = data.get("email")

        if email:

            candidate.add_email(email)

        headline = data.get("headline")

        if headline:

            candidate.headline = headline

        profile = data.get("profile_url")

        if profile:

            candidate.links = Links(

                github=profile

            )

        for skill in data.get(

            "skills",

            []

        ):

            candidate.add_skill(

                Skill(

                    name=skill

                )

            )

        return candidate