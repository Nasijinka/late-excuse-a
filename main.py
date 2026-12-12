"""One excuse for being late, 120 characters or fewer.

Short limit, so the image has to arrive fast: a doorway, a man, a
parrot mid-lesson. Drafts about lifts stopping at every floor and a
toddler's legally binding wave were cut -- the parrot is the one you
can see, and "leaving felt rude" gives the speaker a character flaw
instead of blaming traffic or an alarm.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — a man was teaching his parrot to say 'excuse me' in the "
    "only doorway, and leaving mid-lesson felt rude."
)
MAX_CHARS = 120


def main() -> None:
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= MAX_CHARS
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters)")


if __name__ == "__main__":
    main()
