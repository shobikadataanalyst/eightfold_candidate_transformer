"""
Candidate Domain Model

Defines the canonical Candidate object used
throughout the pipeline.

Every parser converts raw source data into this model.
"""

from dataclasses import dataclass, field
from typing import List, Optional

from models.education import Education
from models.experience import Experience
from models.links import Links
from models.location import Location
from models.provenance import Provenance
from models.skill import Skill


@dataclass
class Candidate:
    """
    Canonical representation of a candidate.

    All pipeline components operate on this object,
    making the system independent of input formats.
    """

    candidate_id: Optional[str] = None

    full_name: Optional[str] = None

    emails: List[str] = field(default_factory=list)

    phones: List[str] = field(default_factory=list)

    location: Optional[Location] = None

    links: Optional[Links] = None

    headline: Optional[str] = None

    years_experience: Optional[float] = None

    skills: List[Skill] = field(default_factory=list)

    experience: List[Experience] = field(default_factory=list)

    education: List[Education] = field(default_factory=list)

    provenance: List[Provenance] = field(default_factory=list)

    overall_confidence: Optional[float] = None

    def add_email(self, email: str) -> None:
        """
        Add an email if it does not already exist.
        """
        if email and email not in self.emails:
            self.emails.append(email)

    def add_phone(self, phone: str) -> None:
        """
        Add a phone number if it does not already exist.
        """
        if phone and phone not in self.phones:
            self.phones.append(phone)

    def add_skill(self, skill: Skill) -> None:
        """
        Add a skill if it does not already exist.
        """
        existing_names = {s.name.lower() for s in self.skills}

        if skill.name.lower() not in existing_names:
            self.skills.append(skill)
    def add_experience(self, experience: Experience) -> None:
        """
        Add an experience record.
        """
        self.experience.append(experience)


    def add_education(self, education: Education) -> None:
        """
        Add an education record.
        """
        self.education.append(education)

    def add_provenance(self, record: Provenance) -> None:
        """
        Add provenance information.
        """
        self.provenance.append(record)