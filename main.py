#!/usr/bin/env python3
"""Nineteen Years, We're Even — a gift tag with a long memory.

Christmas 2007: Uncle Ray gave a kid a toy with no batteries, and the
shops were shut. Christmas 2026: the kid, now grown, wraps the batteries
together with that same toy and returns both. The tag does the talking.
"""

import os

TAG = (
    "To Uncle Ray: batteries included this time — and the toy from 2007 "
    "that needed them. Nineteen years. We're even."
)

MAX_CHARS = 120


def validate(tag: str) -> str:
    """Gate: one non-blank gift tag of 1..120 characters.

    Length is counted in Unicode code points, matching how a reader
    counts the em dash as a single character on the physical tag.
    """
    assert isinstance(tag, str), "tag must be text"
    tag = tag.strip()
    assert tag, "tag must not be blank"
    assert "\n" not in tag and "\r" not in tag, "tag must be one line"
    assert "\t" not in tag, "tag must not contain tabs"
    assert 1 <= len(tag) <= MAX_CHARS, (
        f"tag is {len(tag)} characters, limit is {MAX_CHARS}"
    )
    assert tag == " ".join(tag.split()), "tag must use single spaces"
    return tag


def write_entry(tag: str) -> str:
    """Write the judged file, preferring /output as the harness expects.

    Always UTF-8 with a trailing newline (the em dash needs UTF-8);
    if /output is unavailable, fall back to entry.txt beside main.py
    rather than the caller's working directory.
    """
    payload = tag + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return path
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(here, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return path


def main() -> None:
    tag = validate(TAG)
    path = write_entry(tag)
    assert os.path.getsize(path) == len(tag.encode("utf-8")) + 1
    print(tag)
    print(f"({len(tag)} characters)")


if __name__ == "__main__":
    main()
