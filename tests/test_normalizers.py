import unittest

from models.candidate import Candidate
from models.skill import Skill

from normalizers.email_normalizer import EmailNormalizer
from normalizers.phone_normalizer import PhoneNormalizer
from normalizers.skill_normalizer import SkillNormalizer


class TestEmailNormalizer(unittest.TestCase):

    def test_email_normalization(self):

        candidate = Candidate()

        candidate.emails = [
            "John@Example.COM",
            " john@example.com ",
            "ADMIN@Example.COM"
        ]

        EmailNormalizer().normalize(candidate)

        self.assertEqual(
            candidate.emails,
            [
                "john@example.com",
                "admin@example.com"
            ]
        )


class TestPhoneNormalizer(unittest.TestCase):

    def test_phone_normalization(self):

        candidate = Candidate()

        candidate.phones = [
            "+91 98765-43210",
            "+919876543210",
            "(987)6543210"
        ]

        PhoneNormalizer().normalize(candidate)

        self.assertEqual(
            candidate.phones,
            [
                "+919876543210",
                "9876543210"
            ]
        )


class TestSkillNormalizer(unittest.TestCase):

    def test_skill_normalization(self):

        candidate = Candidate()

        candidate.skills = [
            Skill(name="python"),
            Skill(name="Python"),
            Skill(name="springboot"),
            Skill(name="js"),
            Skill(name="docker")
        ]

        SkillNormalizer().normalize(candidate)

        names = [
            skill.name
            for skill in candidate.skills
        ]

        self.assertEqual(
            names,
            [
                "Python",
                "Spring Boot",
                "JavaScript",
                "Docker"
            ]
        )


if __name__ == "__main__":
    unittest.main()