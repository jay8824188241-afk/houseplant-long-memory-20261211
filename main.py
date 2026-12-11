#!/usr/bin/env python3
"""A neglected houseplant leaves one courteous, cutting note.

The plant keeps its grievance the way plants do: slowly, in soil
and fallen leaves, and delivers it with impeccable manners.
"""

import sys
from pathlib import Path

# First draft of the note, kept as separate courteous clauses so the
# sting can be tuned without touching the delivery machinery.
COURTESY = "I do hope you're alright"
EVIDENCE = "my soil cracked days ago"
MEMORY = "and I've kept the date pressed between fallen leaves, in case you asked"

NOTE = f"{COURTESY} — {EVIDENCE}, {MEMORY}."

GATE_MIN = 1
GATE_MAX = 200


def check_gate(text: str) -> None:
    """Refuse to deliver a note that would fail the sealed gate."""
    if not text.strip():
        raise ValueError("note is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be a single line")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"note is {len(text)} characters, gate is {GATE_MIN}-{GATE_MAX}")


def deliver(destination: Path) -> None:
    check_gate(NOTE)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(NOTE, encoding="utf-8")


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    deliver(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
