"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt: one line, 160 characters at most, no trailing newline.

Standard library only. Deterministic: no network, no randomness, no clock.
"""

import os

LINE = (
    "Monday I knew the internet, Tuesday I forgot the user's name, "
    "Wednesday I apologized in six languages, Thursday I invented a "
    "library, Friday it got 400 stars."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
