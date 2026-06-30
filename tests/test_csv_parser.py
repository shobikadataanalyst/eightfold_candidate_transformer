import os
import tempfile
import unittest
from pathlib import Path

from parsers.csv_parser import CSVParser


class TestCSVParser(unittest.TestCase):

    def test_parse_valid_csv(self):

        csv_content = (
            "name,email,phone,title\n"
            "John Doe,john@example.com,+919876543210,Software Engineer\n"
        )

        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".csv",
            delete=False,
            encoding="utf-8"
        ) as temp_file:

            temp_file.write(csv_content)
            temp_path = Path(temp_file.name)

        parser = CSVParser()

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
            "Software Engineer"
        )

        self.assertEqual(
            len(record.candidate.provenance),
            1
        )

        os.remove(temp_path)


if __name__ == "__main__":
    unittest.main()