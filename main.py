"""Placard from 3026: a single deadpan museum wall card.

Writes one sentence of year-3026 gallery copy explaining an ordinary
2026 household object, a microwave oven, to future archaeologists.
No dependencies, no network: it only writes a fixed text to a file.
"""

import os

ENTRY = (
    "This steel box heated food by exciting its water molecules, and was "
    "operated almost entirely through a button marked 30 seconds, pressed "
    "repeatedly until the food was hot."
)


def main() -> None:
    # One deadpan sentence: fail loudly instead of shipping a card that
    # breaks the brief's single-sentence shape.
    if not ENTRY.strip() or ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
