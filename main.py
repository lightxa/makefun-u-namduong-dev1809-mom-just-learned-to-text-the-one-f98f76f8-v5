"""Mom just learned to text: the one liner.

Candidates considered:
1. An all caps dinner summons, recognisable but expected.
2. Autocorrect turning love into loaf, sweet but small.
3. Mom announcing she can now worry in writing too, then asking
   for a call anyway.

Judge reasoning: the third text captures the whole new channel in
one beat. The technology changes, the mother does not, and the
sign off makes it feel typed by real thumbs.
"""

import os
from pathlib import Path


LINE = (
    "hi honey it's mom, i learned to text so now i can worry in "
    "writing too. call me when you get this. love mom"
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 120
    assert "worry in writing" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
