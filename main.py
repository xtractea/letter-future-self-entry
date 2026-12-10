"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter (one text, 1-500 characters) to
/output/entry.txt for make.fun's program/v1 harness.
"""

import os

LETTER = (
    "Dear future me \u2014 remember the night you refreshed the price at 3 a.m., "
    "sold at the bottom, and woke up to the recovery you had already paid for "
    "with sleep; next time, write the plan down before the fear does, "
    "and let the boring money stay boring."
)

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    text = LETTER.strip()
    assert 1 <= len(text) <= 500, f"letter is {len(text)} chars, must be 1-500"
    assert "\n" not in text, "letter must be a single block of text"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
