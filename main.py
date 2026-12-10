"""Letter to Your Future Self: One Crypto Lesson.

Writes the letter to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to a
repo-relative output/entry.txt only if that raises OSError).
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you chased that green candle at 3 a.m.? "
    "The screen was the only light in the room. "
    "You doubled down on a bounce that never came, then watched your stop "
    "trigger half asleep, and woke up poorer for nothing but impatience. "
    "It cost you a week's pay and a morning of shame. "
    "Since then, no new orders after midnight, and you ask before you "
    "enter \u2014 the plan decides, not the tired version of you. "
    "Keep that promise. I hope you still can."
)


def main() -> None:
    try:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LETTER)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LETTER)


if __name__ == "__main__":
    main()
