"""What the Fridge Grumbles at 2 AM — make.fun text entry.

One line, at most 139 characters: a complaint from the refrigerator
at 2 AM, cold voice taking stock. The fridge plays landlord: the
retaliation is already done (leftovers frozen to the shelf), and the
closing beat is the rent demand plus the shut door.
"""

import os
from pathlib import Path

ENTRY = (
    "Maya, your fridge froze your 2 AM leftovers to the shelf "
    "— rent's due, door stays shut."
)

MAX_CHARS = 139
# Open one-liner band: 50-65% of the cap.
MIN_BAND = 70
MAX_BAND = 90
PERSONA_TERMS = ("fridge", "refrigerator", "2 am", "cold", "door",
                 "leftovers", "shelf")


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars over {MAX_CHARS}"
    assert MIN_BAND <= len(entry) <= MAX_BAND, (
        f"{len(entry)} chars outside {MIN_BAND}-{MAX_BAND} band"
    )
    assert entry.startswith("Maya,"), "named human must open the line"
    lowered = entry.lower()
    hits = [term for term in PERSONA_TERMS if term in lowered]
    assert len(hits) >= 2, f"only {len(hits)} persona terms: {hits}"
    # Ending must be a noun-image / verb-action, never abstract/time.
    assert entry.rstrip(".").endswith("shut"), "ending beat changed"


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
