"""
Flask Application

Web interface for the
Multi-Source Candidate Data Transformer.
"""

from pathlib import Path
import json
import os

from flask import (
    Flask,
    jsonify,
    render_template,
    request
)

from cli.cli import CLI
from merger.merge_engine import MergeEngine
from parsers.csv_parser import CSVParser
from parsers.github_parser import GitHubParser
from parsers.resume_parser import ResumeParser
from pipeline.pipeline import Pipeline
from projection.projector import Projector
from utils.source_type import SourceType
from validation.validator import Validator


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

OUTPUT_FOLDER = "output"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)


pipeline = Pipeline(

    parsers=[

        CSVParser(),

        ResumeParser(),

        GitHubParser()

    ],

    merge_engine=MergeEngine(),

    validator=Validator(),

    projector=Projector()

)


@app.route("/")
def index():

    return render_template("index.html")


@app.route("/transform", methods=["POST"])
def transform():

    input_files = {}

    csv = request.files.get("csv")

    if csv:

        csv_path = Path(
            UPLOAD_FOLDER
        ) / csv.filename

        csv.save(csv_path)

        input_files[
            SourceType.CSV
        ] = csv_path

    resume = request.files.get(
        "resume"
    )

    if resume:

        resume_path = Path(
            UPLOAD_FOLDER
        ) / resume.filename

        resume.save(
            resume_path
        )

        input_files[
            SourceType.RESUME
        ] = resume_path

    github = request.files.get(
        "github"
    )

    if github:

        github_path = Path(
            UPLOAD_FOLDER
        ) / github.filename

        github.save(
            github_path
        )

        input_files[
            SourceType.GITHUB
        ] = github_path

    result = pipeline.run(
        input_files
    )

    output_path = Path(
        OUTPUT_FOLDER
    ) / "candidate_output.json"

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            result,
            file,
            indent=4
        )

    return jsonify(result)


if __name__ == "__main__":

    app.run(
        debug=True
    )