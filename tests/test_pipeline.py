import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from merger.merge_engine import MergeEngine
from parsers.csv_parser import CSVParser
from pipeline.pipeline import Pipeline
from projection.projector import Projector
from utils.source_type import SourceType
from validation.validator import Validator


class TestPipeline(unittest.TestCase):

    def test_pipeline_runs(self):

        with TemporaryDirectory() as temp_dir:

            csv_file = Path(temp_dir) / "candidate.csv"

            csv_file.write_text(
                "name,email,phone,title\n"
                "John Doe,john@example.com,+919876543210,Software Engineer\n",
                encoding="utf-8"
            )

            pipeline = Pipeline(
                parsers=[CSVParser()],
                merge_engine=MergeEngine(),
                validator=Validator(),
                projector=Projector(),
            )

            result = pipeline.run(
                {
                    SourceType.CSV: csv_file
                }
            )

            self.assertIn(
                "candidate",
                result
            )

            self.assertIn(
                "validation",
                result
            )


if __name__ == "__main__":
    unittest.main()