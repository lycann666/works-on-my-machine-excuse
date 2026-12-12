"""It Works on My Machine: One Line Excuse.

Writes the one-line excuse to /output/entry.txt and prints it.
"""

import os

LINE = (
    "It works on my machine — fix-login-FINAL.js lived only on my laptop, "
    "uncommitted since Tuesday, so production met it for the first time "
    "at the 9:02 CEO demo."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
