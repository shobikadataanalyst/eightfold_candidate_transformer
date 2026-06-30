"""
Merge Engine

Combines multiple Candidate objects into
one canonical candidate profile.
"""

from typing import List

from models.candidate import Candidate


class MergeEngine:

    def merge(
        self,
        candidates: List[Candidate]
    ) -> Candidate:

        if not candidates:
            return Candidate()

        merged = Candidate()

        for candidate in candidates:

            # ---------- Scalar Fields ----------

            if not merged.full_name and candidate.full_name:
                merged.full_name = candidate.full_name

            if not merged.headline and candidate.headline:
                merged.headline = candidate.headline

            if not merged.location and candidate.location:
                merged.location = candidate.location

            if not merged.links and candidate.links:
                merged.links = candidate.links

            if (
                merged.years_experience is None
                and candidate.years_experience is not None
            ):
                merged.years_experience = (
                    candidate.years_experience
                )

            # ---------- Emails ----------

            for email in candidate.emails:
                merged.add_email(email)

            # ---------- Phones ----------

            for phone in candidate.phones:
                merged.add_phone(phone)

            # ---------- Skills ----------

            for skill in candidate.skills:
                merged.add_skill(skill)

            # ---------- Education ----------

            merged.education.extend(
                candidate.education
            )

            # ---------- Experience ----------

            merged.experience.extend(
                candidate.experience
            )

            # ---------- Provenance ----------

            merged.provenance.extend(
                candidate.provenance
            )

        return merged