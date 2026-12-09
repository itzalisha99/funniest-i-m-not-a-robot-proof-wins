#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof — writes one line to /output/entry.txt.

The line is a small, true-feeling scene from a body that has learned
nothing: a tongue burned on pizza that was obviously too hot, then
burned again on the very next bite, because blowing on it felt like
enough. Only something with a mouth, impatience, and no memory of
five seconds ago does that twice in a row.

The proof is the repetition: a machine would adjust after the first
burn, but a human knows better and does it anyway.
"""

LINE = "I burned my tongue on pizza I knew was too hot, blew on the next bite anyway, and burned it again."

OUTPUT_PATH = "/output/entry.txt"

MAX_WORDS = 25
MAX_CHARS = 250


def verify_written():
    """Read the entry back and check it against the gate: UTF-8 text,
    1 to 250 characters, not only white space, exactly the line above.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "entry.txt does not match the line"
    assert 1 <= len(text) <= MAX_CHARS, "entry is outside the 1-250 character gate"
    assert text.strip(), "entry is only white space"


def check_limits():
    """Check the line against the judge's own limits, in the program
    itself, so a too-long or multi-sentence line can never ship: at
    most 25 words, and a single sentence that ends on one full stop.
    """
    words = LINE.split()
    assert len(words) <= MAX_WORDS, "line is over the 25-word limit"
    assert LINE.endswith("."), "line does not end on a full stop"
    assert LINE.count(".") == 1, "line is more than one sentence"
    assert "!" not in LINE and "?" not in LINE, "line carries extra sentence ends"


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    verify_written()
    check_limits()


if __name__ == "__main__":
    main()
