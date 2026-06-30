"""
Pipeline

Coordinates the complete candidate transformation workflow.

Responsibilities:
1. Execute all registered parsers.
2. Normalize parsed candidates.
3. Merge candidates.
4. Calculate confidence.
5. Validate merged candidate.
6. Project final output.

The Pipeline contains NO business logic.
It only orchestrates the different layers.
"""

from pathlib import Path
from typing import Any, Dict, List

from confidence.confidence_calculator import ConfidenceCalculator
from merger.merge_engine import MergeEngine
from models.candidate import Candidate
from normalizers.email_normalizer import EmailNormalizer
from normalizers.name_normalizer import NameNormalizer
from normalizers.phone_normalizer import PhoneNormalizer
from normalizers.skill_normalizer import SkillNormalizer
from parsers.parser import Parser
from projection.projector import Projector
from utils.source_type import SourceType
from validation.validator import Validator


class Pipeline:
    """
    Coordinates the complete Candidate Transformation process.

    The Pipeline orchestrates all layers but never performs
    parsing, normalization, merging, confidence calculation
    or validation itself.
    """

    def __init__(
        self,
        parsers: List[Parser],
        merge_engine: MergeEngine,
        validator: Validator,
        projector: Projector,
    ) -> None:
        """
        Initialize the pipeline.
        """

        self.parsers = parsers
        self.merge_engine = merge_engine
        self.validator = validator
        self.projector = projector

        # Confidence calculator
        self.confidence_calculator = ConfidenceCalculator()

        # Register all normalizers here.
        self.normalizers = [
            NameNormalizer(),
            EmailNormalizer(),
            PhoneNormalizer(),
            SkillNormalizer(),
        ]

    def run(
        self,
        input_files: Dict[SourceType, Path]
    ) -> Dict[str, Any]:
        """
        Execute the complete workflow.
        """

        parsed_candidates: List[Candidate] = []

        # ---------------------------------------
        # Parsing Stage
        # ---------------------------------------
        for parser in self.parsers:

            source_path = input_files.get(
                parser.source_type
            )

            if source_path is None:
                continue

            source_records = parser.parse(
                source_path
            )

            for record in source_records:

                if not record.success:
                    continue

                candidate = record.candidate

                # ---------------------------------------
                # Normalization Stage
                # ---------------------------------------
                for normalizer in self.normalizers:
                    candidate = normalizer.normalize(candidate)

                parsed_candidates.append(candidate)

        # ---------------------------------------
        # Merge Stage
        # ---------------------------------------
        merged_candidate = self.merge_engine.merge(
            parsed_candidates
        )

        # ---------------------------------------
        # Confidence Stage
        # ---------------------------------------
        self.confidence_calculator.calculate(
            merged_candidate
        )

        # ---------------------------------------
        # Validation Stage
        # ---------------------------------------
        validation_result = self.validator.validate(
            merged_candidate
        )

        # ---------------------------------------
        # Projection Stage
        # ---------------------------------------
        projected_candidate = self.projector.project(
            merged_candidate
        )

        return {
            "candidate": projected_candidate,
            "validation": validation_result,
        }