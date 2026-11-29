#!/usr/bin/env python
"""Command-line utility for flask-notes-app (powered by flaskforge)."""

import sys


def main():
    try:
        from flaskforge.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import flaskforge. Is it installed in this environment? "
            "(pip install flaskforge)"
        ) from exc
    execute_from_command_line(__file__)


if __name__ == "__main__":
    sys.exit(main())
