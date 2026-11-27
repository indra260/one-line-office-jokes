"""One-Line Office Jokes — make.fun entry.

Writes the competition entry, a single funny line about office life,
to ``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when
that variable is set, for local testing).

Standard library only. Deterministic: the same line on every run, no
network access, no randomness, no clock reads. The gate for this
competition is 1 to 199 characters, checked here before writing so a
bad line fails loudly instead of submitting silently. The file holds
the line exactly as judged, with no trailing newline added.
"""

from __future__ import annotations

import os
import sys

ENTRY_TEXT = (
    "Our Monday meeting could have been an email, but then no one "
    "would have seen me nod at a spreadsheet I opened for the first "
    "time mid-sentence."
)

# Sealed scorer gate for u-markk-st-one-line-office-jokes-a51f2bcc:
# entry.txt must be UTF-8 text of 1 to 199 characters.
MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    """Validate the line against the gate, then write it out."""
    line = ENTRY_TEXT.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(
            f"entry is {len(line)} characters, outside the gate "
            f"{MIN_CHARS}..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
