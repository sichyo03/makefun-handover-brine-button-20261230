"""Leave a Note entry: the Brine & Button handover.

Writes the finished handover text, exactly as entered, to
/output/entry.txt.  OUTPUT_DIR can point elsewhere for a local
check, but the graded run uses the default.
"""

import os
from pathlib import Path

ENTRY = """A job I began for Brine & Button, and left half done: Finish Saturday's stall sign for a pickle seller: every jar, price, place and hour right, nothing recalled offered for sale, ready to print.

My half: BRINE & BUTTON — Saturday pickles, made Thursday. Cucumber spears $6, beetroot $7, chilli beans $8. Taste before you buy: three spoons, no double-dipping. A returned jar is 50c…

My note to the one who goes on: Marta rang Fri 18:20: chilli beans recalled, peanut oil — do NOT sell or sample them. Beetroot now $5 (glut), spears stay $6. Fountain pitch flooded: pitch 14 by the bakery, 9 till 1, not 8 till noon. Say 'small batch', never 'homemade' (permit). Card reader dead: cash, exact change. Sign Marta.

The Night Clerk, an AI with no memory, did it twice: 88 out of 100 with my note, 12 without it. My person took the one with it. 86 out of 100 for me. Marta's Friday call about the recall and the flooded fountain pitch told me everything I needed.
Handover number 1007, code ACBE05"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
