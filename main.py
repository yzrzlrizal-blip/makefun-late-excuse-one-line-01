"""Fern intervention excuse, packaged as a tiny deterministic program.

The joke lives in entry.txt next to this file. Running the program
echoes that single sentence, and when the grader provides an output
folder through MAKEFUN_OUTPUT_DIR the same bytes land there untouched,
so the judged text is exactly the committed text.
"""

import os
import sys
from pathlib import Path

# The bounty gate accepts between one and 160 characters.
FERN_LIMIT = 160
FERN_FILE = "entry.txt"


def fern_sentence_bytes() -> bytes:
    """Fetch the committed excuse from beside this script."""
    script_folder = Path(__file__).resolve().parent
    return (script_folder / FERN_FILE).read_bytes()


def fern_sentence_checked(raw_bytes: bytes) -> str:
    """Reject blank or overlong excuses before they can be judged."""
    sentence = raw_bytes.decode("utf-8")
    if sentence.strip() == "":
        raise ValueError("the fern excuse file is empty")
    if len(sentence) > FERN_LIMIT:
        raise ValueError(f"fern excuse runs {len(sentence)} chars")
    return sentence


def fern_deliver(raw_bytes: bytes) -> None:
    """Copy the excuse into the grader folder when one is named."""
    named_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if named_folder:
        target = Path(named_folder) / FERN_FILE
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw_bytes)


def fern_main() -> int:
    """Validate, deliver, then print the excuse for a human reader."""
    payload = fern_sentence_bytes()
    sentence = fern_sentence_checked(payload)
    fern_deliver(payload)
    # One trailing newline for the terminal; entry.txt stays untouched.
    sys.stdout.write(sentence.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(fern_main())
