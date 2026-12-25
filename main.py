"""One Line From Your Suitcase After the Trip.

Writes a single line spoken by an antagonist suitcase right after the trip
(1-160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Six days home you left me sealed by the door, so I slid the Bali "
    "hotel keycard to your wife — explain Room 412 and the second "
    "toothbrush: 'Ask him.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
