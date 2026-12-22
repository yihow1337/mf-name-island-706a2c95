#!/usr/bin/env python3
"""Emit this competition's artifact: the name and one-line legend of an
uncharted island.

The entry text lives in ``entry.txt`` next to this script. We copy it out
verbatim to the output directory so that every run produces byte-for-byte
identical output (the grader runs the program twice and compares).
"""

import os
from pathlib import Path


def output_dir() -> Path:
    """Where the grader expects the artifact."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def read_entry() -> str:
    """The island name and legend, read from the source beside this script.

    A single trailing newline is dropped so the artifact is exactly the
    legend with no wasted whitespace, regardless of how the source is saved.
    """
    source = Path(__file__).resolve().parent / "entry.txt"
    return source.read_text(encoding="utf-8").rstrip("\n")


def main() -> None:
    text = read_entry()
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Deterministic: the same bytes on every run.
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
