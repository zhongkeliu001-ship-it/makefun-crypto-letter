"""Letter to Your Future Self: One Crypto Lesson.

Writes a single short letter to /output/entry.txt.
Standard library only; deterministic output.
"""

# The letter's point, in my own words: a costly mistake is only wasted if
# it is forgotten. This script preserves one hard-won habit — verifying an
# address aloud before sending — in the form of a note from the person who
# paid for it to the person who must not pay again.
import os

LETTER = (
    "Dear Future Me,\n"
    "\n"
    "Remember the night you sent 0.05 ETH to the wrong address. "
    "You copied it from a chat, skipped the check, and watched the "
    "transaction confirm to a stranger. It cost you a month of savings "
    "and a week of sleep.\n"
    "\n"
    "Now you read the first and last four characters out loud, every "
    "single time, even when you are in a hurry. Especially then.\n"
    "\n"
    "Keep the habit. It is cheaper than the lesson was.\n"
    "\n"
    "Yours, December 2026"
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
