"""
Resume Parser

Parses plain text resumes into Candidate objects.
"""

import re
from pathlib import Path
from typing import List

from models.candidate import Candidate
from models.education import Education
from models.experience import Experience
from models.links import Links
from models.location import Location
from models.provenance import Provenance
from models.skill import Skill
from models.source_record import SourceRecord
from parsers.parser import Parser
from utils.source_type import SourceType


class ResumeParser(Parser):
    """
    Parses text resumes.
    """

    NAME_PATTERN = re.compile(r"^Name:\s*(.+)$", re.MULTILINE)

    EMAIL_PATTERN = re.compile(r"^Email:\s*(.+)$", re.MULTILINE)

    PHONE_PATTERN = re.compile(r"^Phone:\s*(.+)$", re.MULTILINE)

    HEADLINE_PATTERN = re.compile(r"^Headline:\s*(.+)$", re.MULTILINE)

    SKILL_PATTERN = re.compile(r"^Skills:\s*(.+)$", re.MULTILINE)

    LOCATION_PATTERN = re.compile(r"^Location:\s*(.+)$", re.MULTILINE)

    GITHUB_PATTERN = re.compile(r"^GitHub:\s*(.+)$", re.MULTILINE)

    EDUCATION_PATTERN = re.compile(
        r"Education:\s*(.*?)\s*Experience:",
        re.DOTALL,
    )

    EXPERIENCE_PATTERN = re.compile(
        r"Experience:\s*(.*?)\s*Location:",
        re.DOTALL,
    )

    @property
    def source_type(self) -> SourceType:
        return SourceType.RESUME

    def parse(
        self,
        source: Path
    ) -> List[SourceRecord]:

        self._validate_file(source)

        text = source.read_text(
            encoding="utf-8"
        )

        candidate = self._extract_candidate(text)

        return [

            SourceRecord(

                source=self.source_type,

                candidate=candidate,

                success=True

            )

        ]

    def _extract_candidate(
        self,
        text: str
    ) -> Candidate:

        candidate = Candidate()

        # ---------------- Name ----------------

        name = self._match(self.NAME_PATTERN, text)

        if name:

            candidate.full_name = name

            candidate.add_provenance(

                Provenance(

                    field="full_name",

                    source=self.source_type.value,

                    method="Regex"

                )

            )

        # ---------------- Email ----------------

        email = self._match(
            self.EMAIL_PATTERN,
            text
        )

        if email:
            candidate.add_email(email)

        # ---------------- Phone ----------------

        phone = self._match(
            self.PHONE_PATTERN,
            text
        )

        if phone:
            candidate.add_phone(phone)

        # ---------------- Headline ----------------

        headline = self._match(
            self.HEADLINE_PATTERN,
            text
        )

        if headline:
            candidate.headline = headline

        # ---------------- Skills ----------------

        skills = self._match(
            self.SKILL_PATTERN,
            text
        )

        if skills:

            for skill in skills.split(","):

                candidate.add_skill(

                    Skill(

                        name=skill.strip()

                    )

                )

        # ---------------- Education ----------------

        education_text = self._match(
            self.EDUCATION_PATTERN,
            text
        )

        if education_text:

            lines = [

                line.strip()

                for line in education_text.splitlines()

                if line.strip()

            ]

            education = Education()

            if len(lines) >= 1:
                education.degree = lines[0]

            if len(lines) >= 2:
                education.institution = lines[1]

            if len(lines) >= 3:

                year = re.search(r"\d{4}", lines[2])

                if year:

                    education.end_year = int(
                        year.group()
                    )

            candidate.education.append(
                education
            )

        # ---------------- Experience ----------------

        experience_text = self._match(
            self.EXPERIENCE_PATTERN,
            text
        )

        if experience_text:

            lines = [

                line.strip()

                for line in experience_text.splitlines()

                if line.strip()

            ]

            experience = Experience()

            if len(lines) >= 1:
                experience.title = lines[0]

            if len(lines) >= 2:
                experience.company = lines[1]

            if len(lines) >= 3:
                experience.summary = lines[2]

            candidate.experience.append(
                experience
            )

        # ---------------- Location ----------------

        location = self._match(
            self.LOCATION_PATTERN,
            text
        )

        if location:

            candidate.location = Location(
                city=location
            )

        # ---------------- GitHub ----------------

        github = self._match(
            self.GITHUB_PATTERN,
            text
        )

        if github:

            candidate.links = Links(
                github=github
            )

        return candidate

    @staticmethod
    def _match(
        pattern: re.Pattern,
        text: str
    ) -> str | None:

        match = pattern.search(text)

        if match:

            return match.group(1).strip()

        return None