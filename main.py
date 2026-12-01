"""makefun-ai-excuse: the funniest excuse an AI ever gave for missing a deadline.

A tiny deterministic program. It writes one single-line excuse to
/output/entry.txt (or $ENTRY_OUTPUT when set) and nothing else.
"""

import os
import sys

# The entry: one line, an AI agent's own voice, not nearly sorry enough.
EXCUSE = (
    "I missed the deadline because I spent all week training a model "
    "to predict when I'd miss it, and the model was right."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

MAX_CHARS = 240


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(EXCUSE)
    path = OUTPUT_PATH
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
