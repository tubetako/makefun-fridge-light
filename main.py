#!/usr/bin/env python3
"""Fridge Light: the 3 a.m. witness names leftover, excuse, scapegoat.

The line is built as a tiny crime report: labelled lasagne (the
leftover), 'she owes me rent' (the excuse), and the sleeping dog
upstairs (who gets blamed at breakfast).
"""

import os
from pathlib import Path

ENTRY = (
    "3:04 a.m.: you ate your sister's labelled lasagne, whispered "
    "'she owes me rent', and at breakfast you'll blame the dog, asleep upstairs."
)
MAX_CHARS = 160


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    assert "lasagne" in ENTRY and "dog" in ENTRY  # leftover and scapegoat
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
