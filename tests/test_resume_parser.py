import os
import tempfile
import unittest
from pathlib import Path

from parsers.resume_parser import ResumeParser


class TestResumeParser(unittest.TestCase):

    def test_parse_resume(self):

        resume_text = """
Name: John Doe
Email: john@example.com
Phone: +919876543210
Headline: Senior Python Developer
Skills: Python, SQL, Docker
"""

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".txt",
            delete=False,
            encoding="utf-8"
        ) as temp_file:

            temp_file.write(resume_text)
            temp_path = Path(temp_file.name)

        parser = ResumeParser()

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
            record.candidate.phones,
            ["+919876543210"]
        )

        self.assertEqual(
            record.candidate.headline,
            "Senior Python Developer"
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
            record.candidate.skills[1].name,
            "SQL"
        )

        self.assertEqual(
            record.candidate.skills[2].name,
            "Docker"
        )

        self.assertEqual(
            len(record.candidate.provenance),
            1
        )

        os.remove(temp_path)


if __name__ == "__main__":
    unittest.main()