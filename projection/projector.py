"""
Projector

Projects a canonical Candidate object into
a JSON-compatible dictionary.
"""

from typing import Any, Dict

from models.candidate import Candidate


class Projector:
    """
    Converts Candidate objects into
    JSON-compatible dictionaries.
    """

    def project(
        self,
        candidate: Candidate
    ) -> Dict[str, Any]:
        """
        Convert Candidate into a JSON-compatible dictionary.
        """

        return {

            # ---------------- Basic Information ----------------

            "full_name": candidate.full_name,

            "emails": candidate.emails,

            "phones": candidate.phones,

            "headline": candidate.headline,

            "location": (
                candidate.location.city
                if candidate.location
                else None
            ),

            # ---------------- Links ----------------

            "github": (
                candidate.links.github
                if candidate.links
                else None
            ),

            "linkedin": (
                candidate.links.linkedin
                if candidate.links
                else None
            ),

            "portfolio": (
                candidate.links.portfolio
                if candidate.links
                else None
            ),

            # ---------------- Skills ----------------

            "skills": [

                skill.name

                for skill in candidate.skills

            ],

            # ---------------- Education ----------------

            "education": [

                {

                    "institution": education.institution,

                    "degree": education.degree,

                    "field": education.field,

                    "end_year": education.end_year

                }

                for education in candidate.education

            ],

            # ---------------- Experience ----------------

            "experience": [

                {

                    "company": experience.company,

                    "title": experience.title,

                    "start": experience.start,

                    "end": experience.end,

                    "summary": experience.summary

                }

                for experience in candidate.experience

            ],

            # ---------------- Confidence ----------------

            "overall_confidence": candidate.overall_confidence

        }