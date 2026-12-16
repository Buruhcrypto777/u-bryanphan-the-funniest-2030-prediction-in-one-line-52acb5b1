#!/usr/bin/env python3
"""Write one funny, plausible prediction about life in 2030.

The chosen line imagines AI clones taking over a Monday meeting.
That premise is close enough to current workplace tools to feel
believable, while the ending preserves the most stubborn office
habit of all: turning a message that needed no meeting into yet
another meeting. The specific weekday and follow-up duration make
the scene concrete, and the punchline arrives in the final clause.

The program uses only Python's standard library. It writes the
prediction as UTF-8 text to ``entry.txt`` inside the directory named
by the ``OUTPUT_DIR`` environment variable, defaulting to ``/output``.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "In 2030, our AI clones will attend the Monday meeting, agree it "
    "could have been an email, then schedule a 30-minute follow-up "
    "to discuss the email."
)
MAX_CHARACTERS = 160


def validate_entry(text: str) -> str:
    """Return ``text`` if it satisfies the one-line entry limits."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry text has {len(text)} characters; "
            f"the limit is {MAX_CHARACTERS}"
        )
    return text


def write_entry(output_dir: Path) -> Path:
    """Validate and write the prediction, returning its file path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(validate_entry(ENTRY_TEXT), encoding="utf-8")
    return entry_path


def main() -> None:
    """Write the prediction to the configured output directory."""
    write_entry(Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
