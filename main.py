"""One Line From Your Suitcase After the Trip.

Writes a single deadpan line spoken by a suitcase right after the trip
(1-160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "You packed twelve outfits for three days, wore one hoodie, and left "
    "me unopened by the door all week, pickling the other eleven."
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
