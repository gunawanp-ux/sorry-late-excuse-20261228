"""Sorry I'm Late: the one-line excuse contest.

Writes one funny excuse for a late reply (at most 160 characters)
to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Sorry, I typed this reply in my head three times, nodded "
    "approvingly, and only just noticed my thumbs never got the memo."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
