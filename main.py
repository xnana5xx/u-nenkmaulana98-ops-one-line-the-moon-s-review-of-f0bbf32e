#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes exactly one line to /output/entry.txt, in the voice of the Moon
reviewing Earth after four billion years of pulling its tides.
Deterministic, standard library only, no network access.
"""

import os

REVIEW = (
    "I have tugged your oceans for four billion years, and your "
    "thank-you note is a love song about how lonely I look."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    # The gate accepts 1 to 140 characters; refuse to write anything
    # outside it rather than submitting a line that can never be judged.
    if not 1 <= len(REVIEW) <= 140:
        raise ValueError(
            f"review is {len(REVIEW)} characters; gate needs 1-140"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
