#!/usr/bin/env python3
"""Entry point for the 'Call the Bitcoin number' sprint.

The whole submission is a single Bitcoin price call. This script keeps
the call in one constant, sanity-checks it against the sprint's format
rules, and writes it (plus a trailing newline) to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path

# The call itself: the number leads, one sentence of reasoning follows.
CALL_LINE = "$47,250. The 5 December capitulation to $40,833 flushed the leverage out - a $25 million corporate margin call was the climax print - so Sunday's thin book meets short covering, not new sellers, and price reclaims the $45,500 breakdown level."

CHAR_LIMIT = 280


def check_call(text: str) -> None:
    """Raise ValueError if the call breaks the sprint's format rules."""
    if len(text) > CHAR_LIMIT:
        raise ValueError("call exceeds the 280 character limit")
    if "\n" in text or "\r" in text:
        raise ValueError("call must be a single line")
    if text != text.strip():
        raise ValueError("call must not carry surrounding whitespace")


def target_dir() -> Path:
    """Resolve the output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def payload_bytes() -> bytes:
    """Return the exact bytes destined for entry.txt."""
    return (CALL_LINE + "\n").encode("utf-8")


def run() -> None:
    check_call(CALL_LINE)
    folder = target_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(payload_bytes())


if __name__ == "__main__":
    run()
