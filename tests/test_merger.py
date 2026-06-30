import unittest

from merger.merge_engine import MergeEngine
from models.candidate import Candidate
from models.skill import Skill


class TestMergeEngine(unittest.TestCase):

    def test_merge_candidates(self):

        candidate1 = Candidate()

        candidate1.add_email("john@example.com")
        candidate1.add_phone("+919876543210")
        candidate1.add_skill(Skill(name="Python"))

        candidate2 = Candidate()

        candidate2.add_email("admin@example.com")
        candidate2.add_phone("+919999999999")
        candidate2.add_skill(Skill(name="Docker"))

        merged = MergeEngine().merge(
            [candidate1, candidate2]
        )

        self.assertEqual(
            merged.emails,
            [
                "john@example.com",
                "admin@example.com"
            ]
        )

        self.assertEqual(
            merged.phones,
            [
                "+919876543210",
                "+919999999999"
            ]
        )

        self.assertEqual(
            len(merged.skills),
            2
        )

        self.assertEqual(
            merged.skills[0].name,
            "Python"
        )

        self.assertEqual(
            merged.skills[1].name,
            "Docker"
        )

    def test_merge_empty_list(self):

        merged = MergeEngine().merge([])

        self.assertEqual(
            merged.emails,
            []
        )

        self.assertEqual(
            merged.phones,
            []
        )

        self.assertEqual(
            merged.skills,
            []
        )


if __name__ == "__main__":
    unittest.main()