"""
Application Entry Point

Starts the Candidate Transformer.
"""

from cli.cli import CLI


def main() -> None:
    """
    Application entry point.

    Creates the CLI and starts the
    transformation workflow.
    """

    CLI().execute()


if __name__ == "__main__":
    main()