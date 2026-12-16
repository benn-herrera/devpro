"""What the install modules share: the kbase skill's directory and the kb-tools package's destination
inside it, UTF-8 text reading that keeps each line's ending, and the stderr report of what an install
left alone."""

import sys
from pathlib import Path

from devpro.errors import InputError

KBASE_SKILL_DIR = "skills/kbase"
# Below ROOT: where the kb-tools package is delivered, inside the kbase skill's own directory.
KB_TOOLS_DIR = f"{KBASE_SKILL_DIR}/kb-tools"


def untranslated_text(path: Path) -> str:
    """`path`'s text, decoded as UTF-8 with no newline translation so a rewrite keeps each line's own
    ending. Raises what opening or decoding it raises."""
    with path.open("r", encoding="utf-8", newline="") as handle:
        return handle.read()


def utf8_text(path: Path) -> str:
    """`path`'s `untranslated_text`. A file that cannot be read or decoded is refused, naming it."""
    try:
        return untranslated_text(path)
    except (OSError, UnicodeError) as exc:
        raise InputError(f"'{path}' is not readable UTF-8 text: {exc}") from exc


def report_left_alone(message: str) -> None:
    """Print `message`, naming something the install left alone or skipped, on stderr: the write log
    is stdout, which the preflight discards, and this report is owed on every run."""
    print(message, file=sys.stderr)
