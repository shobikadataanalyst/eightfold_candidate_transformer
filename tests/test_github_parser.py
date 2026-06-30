import json
import os
import tempfile
import unittest
from pathlib import Path

from parsers.github_parser import GitHubParser


class TestGitHubParser(unittest.TestCase):

    def test_parse_github_profile(self):

        github_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "headline": "Backend Developer",
            "profile_url": "https://github.com/johndoe",
            "skills": [
                "Python",
                "FastAPI",
                "Docker"
            ]
        }

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            delete=False,
            encoding="utf-8"
        ) as temp_file:

            json.dump(github_data, temp_file)
            temp_path = Path(temp_file.name)

        parser = GitHubParser()

        records = parser.parse(temp_path)

        self.assertEqual(len(records), 1)

        record = records[0]

        self.assertTrue(record.success)

        self.assertEqual(
            record.candidate.full_name,
            "John Doe"
        )

        self.assertEqual(
            record.candidate.emails,
            ["john@example.com"]
        )

        self.assertEqual(
            record.candidate.headline,
            "Backend Developer"
        )

        self.assertIsNotNone(
            record.candidate.links
        )

        self.assertEqual(
            record.candidate.links.github,
            "https://github.com/johndoe"
        )

        self.assertEqual(
            len(record.candidate.skills),
            3
        )

        self.assertEqual(
            record.candidate.skills[0].name,
            "Python"
        )

        self.assertEqual(
            len(record.candidate.provenance),
            1
        )

        os.remove(temp_path)


if __name__ == "__main__":
    unittest.main()