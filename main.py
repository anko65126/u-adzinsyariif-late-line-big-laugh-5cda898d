#!/usr/bin/env python3
"""Produce the late-to-work excuse for Late Line, Big Laugh.

The entry is one fixed line: the speaker left with time to spare and still
arrived late because the train stopped for a pigeon. The program writes it
to /output/entry.txt, checking the published gate first: UTF-8 text of 1 to
140 characters, a single line, nothing but the line. It reads the file back
to confirm the bytes match.
"""

import os

ENTRY = (
    "I left at 7:40 with 50 minutes to spare and arrived at 9:03 because "
    "my train stopped 23 minutes to let a pigeon finish crossing the tracks."
)

OUT = "/output/entry.txt"
CHAR_LIMIT = 140


def gate_ok(text):
    """Raise unless text passes the published gate; return its length."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {CHAR_LIMIT} cap")
    return len(text)


def main():
    chars = gate_ok(ENTRY)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(OUT, encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("round-trip mismatch: file differs from entry")
    if len(back.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        raise ValueError("round-trip mismatch: byte length differs")
    gate_ok(back)
    print(f"wrote {OUT}: {chars} chars")
    print(back)


if __name__ == "__main__":
    main()
