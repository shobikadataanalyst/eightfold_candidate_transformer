"""
Validator

Validates canonical Candidate objects.
"""

import re
from typing import Dict, List

from models.candidate import Candidate


class Validator:
    """
    Validates candidate information.
    """

    EMAIL_PATTERN = re.compile(

        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    )

    PHONE_PATTERN = re.compile(

        r"^\+?[0-9]{7,15}$"

    )

    def validate(
        self,
        candidate: Candidate
    ) -> Dict:

        errors: List[Dict[str, str]] = []

        self._validate_name(candidate, errors)

        self._validate_emails(candidate, errors)

        self._validate_phones(candidate, errors)

        return {

            "valid": len(errors) == 0,

            "errors": errors

        }

    def _validate_name(

        self,

        candidate: Candidate,

        errors: List[Dict[str, str]]

    ) -> None:

        if not candidate.full_name:

            errors.append(

                {

                    "field": "full_name",

                    "message": "Missing candidate name"

                }

            )

    def _validate_emails(

        self,

        candidate: Candidate,

        errors: List[Dict[str, str]]

    ) -> None:

        for email in candidate.emails:

            if not self.EMAIL_PATTERN.match(email):

                errors.append(

                    {

                        "field": "emails",

                        "message": f"Invalid email: {email}"

                    }

                )

    def _validate_phones(

        self,

        candidate: Candidate,

        errors: List[Dict[str, str]]

    ) -> None:

        for phone in candidate.phones:

            if not self.PHONE_PATTERN.match(phone):

                errors.append(

                    {

                        "field": "phones",

                        "message": f"Invalid phone: {phone}"

                    }

                )