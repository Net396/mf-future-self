"""Entry for make.fun bounty: Letter to Your Future Self: One Crypto Lesson.

Writes the entry text (<= 500 chars) to /output/entry.txt.
"""

import os

TEXT = "Dear future me: the coin you FOMO'd into at 3 a.m. is not a retirement plan. Remember this feeling — the sick stomach, the red candles — and next time buy the boring thing, hold it, and go outside."


def main() -> None:
    assert 1 <= len(TEXT) <= 500, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
