"""One Line From Your Suitcase After the Trip.

Writes a single line spoken by a suitcase still loyal to Ana, the late wife,
(1-160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "I carried Ana's wedding dress to Lisbon and her ashes home; "
    "pack me for Maya, Daniel, and I stay locked forever."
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
