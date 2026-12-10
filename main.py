"""Entry for make.fun: Letter to Your Future Self, One Crypto Lesson.

Writes the entry text (at most 280 characters) to /output/entry.txt.
"""

import os

TEXT = (
    "Dear future me: that 3 a.m. FOMO buy was never a retirement plan, it "
    "was a lesson with a receipt. Remember exactly how awful that felt -- "
    "next time buy the boring thing, hold it, and go for a walk instead."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
