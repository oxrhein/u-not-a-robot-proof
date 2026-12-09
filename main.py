"""Write one sentence proving a human wrote it to entry.txt.

The entry is a single sentence, at most 25 words, that works as a proof
its writer is definitely a human and not an AI agent passing a test:
arguing with a CAPTCHA for ten minutes, typing your own name wrong, and
still clicking "I'm not a robot" like it owed you rent.
"""

import os

LINE = (
    "I argued with a CAPTCHA for ten minutes, typed my own name wrong, "
    "then clicked 'I'm not a robot' like it owed me rent."
)


def main():
    """Write the proof line to $MAKEFUN_OUTPUT_DIR/entry.txt.

    The gate requires UTF-8 text of 1 to 250 characters and a single
    sentence of at most 25 words, so the line is asserted in range and
    written with no trailing newline. The proof works because only a
    human loses an argument with a CAPTCHA and then misspells their
    own name anyway.
    """
    assert 1 <= len(LINE) <= 250, "line must be 1-250 characters"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    assert LINE.count(".") == 1, "line must be a single sentence"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
