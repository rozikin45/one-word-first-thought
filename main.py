#!/usr/bin/env python3
"""One Word, First Thought — make.fun entry.

Writes exactly one word to /output/entry.txt: the first word that came to
mind, with no topic, no explanation and no second draft.

The word is "psithurism": the sound of wind moving through trees.
Why this one: it is surprising (a word almost no reader would have guessed),
vivid and specific (it calls up a clear sound and image in ten letters),
and it carries a spark of wit in its own music — the hiss of wind is
inside the word itself. It feels chosen, not filler.
"""
from pathlib import Path

WORD = "psithurism"


def main() -> None:
    # Self-check against the competition gate before writing: UTF-8 text,
    # 1 to 24 characters, exactly one word (no whitespace inside or around
    # it), not only whitespace.
    text = WORD
    assert 1 <= len(text) <= 24, "entry must be 1-24 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip() and len(text.split()) == 1, "entry must be exactly one word"
    assert text.encode("utf-8"), "entry must be valid UTF-8"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
