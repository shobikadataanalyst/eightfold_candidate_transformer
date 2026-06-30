"""
Skill Normalizer

Canonicalizes candidate skills.
"""

from models.candidate import Candidate
from normalizers.normalizer import Normalizer


class SkillNormalizer(Normalizer):
    """
    Normalizes candidate skills into canonical names.
    """

    SKILL_MAPPING = {

        "java": "Java",

        "springboot": "Spring Boot",

        "spring boot": "Spring Boot",

        "javascript": "JavaScript",

        "js": "JavaScript",

        "python": "Python",

        "docker": "Docker",

        "aws": "AWS",

        "kubernetes": "Kubernetes",

        "mysql": "MySQL",

        "postgresql": "PostgreSQL"

    }

    def normalize(self, candidate: Candidate) -> Candidate:

        seen = set()

        normalized = []

        for skill in candidate.skills:

            lookup = skill.name.strip().lower()

            canonical = self.SKILL_MAPPING.get(

                lookup,

                skill.name.strip()

            )

            if canonical not in seen:

                seen.add(canonical)

                skill.name = canonical

                normalized.append(skill)

        candidate.skills = normalized

        return candidate