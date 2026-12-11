#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest popup line to /output/entry.txt
and prints the same line to stdout.

Design of the line (189 characters, one line, plain text):
- Opens with a fake phone call from the tabs themselves, so the
  loss is announced before the user can pretend it is avoidable.
- "They said goodbye" makes the 40 unsaved tabs already gone,
  which is the honest version of what "restart required" means.
- The update is then exposed as unwanted and useless: something
  nobody asked for, fixing a bug nobody ever had.
- It ends mid-sentence on the work that actually matters, so the
  timing of the interruption is the punchline, not an afterthought.
"""

import os
import sys

# The entry: a single line of plain text, 189 characters.
ENTRY_TEXT = (
    "Your 40 unsaved tabs called. They said goodbye. "
    "Restart required to install an update you didn't ask for, "
    "fixing a bug you never had, right in the middle of "
    "the thing that actually matters."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the gate rules: 1-199 chars, non-blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > 199:
        raise ValueError("entry text is %d chars, over the 199 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    return text


def main():
    """Validate the line, write it, and print the same line."""
    text = validate(ENTRY_TEXT)
    # Make sure the output directory exists, but never delete it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write with a fixed name in UTF-8, then make it readable.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # stdout must match the file exactly, so print the same string.
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
