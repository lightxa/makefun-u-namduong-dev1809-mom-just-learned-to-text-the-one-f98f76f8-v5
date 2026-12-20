"""One line entry: a mom's first text after learning to text.

Candidates considered:
1. HELLO DEAR THIS IS MOM I AM TEXTING FROM THE GROCERY STORE DO WE NEED
   EGGS ALSO WHY IS EVERYONE STARING AT MY CAPS
2. Hello dear, this is Mom, please confirm you received this, also the
   neighbor's wifi password is still password right
3. hi honey it's mom, i learned to text so now i can worry in writing
   too. call me when you get this. love mom

Judge reasoning: Candidate 3 wins because the twist is emotional, not
just formatting. Worrying in writing names exactly what a mom does with
a new channel, the lowercase run-on rhythm sounds like a real first
text, and asking for a call right after texting is the specific,
recognizable contradiction that lands the joke at the end.
"""

import os
from pathlib import Path

LINE = (
    "hi honey it's mom, i learned to text so now i can worry in writing "
    "too. call me when you get this. love mom"
)
MAX_CHARS = 120


def build_entry() -> str:
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, "entry exceeds character limit"
    return LINE


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    entry = build_entry()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
