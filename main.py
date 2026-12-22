#!/usr/bin/env python3
"""Write the strangest gift tag found under the Christmas tree.

The cat has seen the Elf on the Shelf move — twice — and names its price
for silence. The tag text is written verbatim (plus a trailing newline)
to ``entry.txt`` in the output directory.
"""

import os
from pathlib import Path

GIFT_TAG_TEXT = "To: Elf on the Shelf. From: The Cat. I saw you move. Twice. Silence costs one tuna."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(GIFT_TAG_TEXT + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(entry_path)
    print(len(GIFT_TAG_TEXT))


if __name__ == "__main__":
    main()
