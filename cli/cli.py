"""
CLI

Command Line Interface for the Candidate Transformer.
"""

from argparse import ArgumentParser
from pathlib import Path
import json

from merger.merge_engine import MergeEngine
from parsers.csv_parser import CSVParser
from parsers.github_parser import GitHubParser
from parsers.resume_parser import ResumeParser
from pipeline.pipeline import Pipeline
from projection.projector import Projector
from utils.source_type import SourceType
from validation.validator import Validator


class CLI:
    """
    Handles all command-line interaction.

    The CLI is responsible only for:
    - Parsing command-line arguments
    - Constructing the pipeline
    - Executing the pipeline
    - Displaying results
    """

    def __init__(self) -> None:

        self.pipeline = Pipeline(

            parsers=[

                CSVParser(),

                ResumeParser(),

                GitHubParser()

            ],

            merge_engine=MergeEngine(),

            validator=Validator(),

            projector=Projector()

        )

    def build_parser(self) -> ArgumentParser:
        """
        Build the command-line parser.
        """

        parser = ArgumentParser(

            description="Multi-Source Candidate Data Transformer"

        )

        parser.add_argument(

            "--csv",

            type=Path,

            required=False,

            help="Path to recruiter CSV"

        )

        parser.add_argument(

            "--resume",

            type=Path,

            required=False,

            help="Path to Resume TXT"

        )

        parser.add_argument(

            "--github",

            type=Path,

            required=False,

            help="Path to GitHub JSON"

        )

        return parser

    def execute(self) -> None:
        """
        Execute the complete application.
        """

        parser = self.build_parser()

        args = parser.parse_args()

        input_files = {}

        if args.csv:
            input_files[SourceType.CSV] = args.csv

        if args.resume:
            input_files[SourceType.RESUME] = args.resume

        if args.github:
            input_files[SourceType.GITHUB] = args.github

        result = self.pipeline.run(input_files)

        print(json.dumps(result, indent=4))