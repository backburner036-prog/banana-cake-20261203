#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the brown-butter banana pound cake recipe to /output/entry.txt.
Python 3 standard library only, deterministic, no network access.
"""

import os
import sys

ENTRY = (
    "Brown-Butter Banana Pound Cake\n"
    "Caramelised butter, black-spotted bananas, crackling sugar crust: "
    "buttery, damp, loud with banana.\n"
    "454 g each: plain flour, soft butter, caster sugar, eggs (about 8), "
    "very ripe bananas, mashed.\n"
    "Cream butter+sugar 4 min till pale. Beat in eggs one by one, then "
    "bananas+1 tsp vanilla.\n"
    "Fold in flour+2 tsp baking powder+1/2 tsp salt, 12 strokes only; "
    "stop while streaky.\n"
    "Bake 175°C (350°F) in a lined 23 cm loaf tin, 60-65 min; skewer "
    "comes out with damp crumbs.\n"
    "Cool 15 min in tin, then on a rack.\n"
    "Serve warm with salted butter — the crust crackles, the crumb "
    "stays damp for days.\n"
    "Variations: (1) Chocolate swirl: fold 100 g dark chips+2 tbsp cocoa "
    "through half the batter. (2) Tropical: swap 100 g banana for "
    "crushed pineapple, add 50 g toasted coconut.\n"
    "Tips: (1) Bananas must be black-spotted — yellow ones bake bland. "
    "(2) Never overmix after flour: 12 strokes keeps the crumb moist. "
    "(3) Tent foil at 45 min so the top browns without drying."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000
# Winner-pattern target band from the coordinator's analysis of the
# same sponsor's finalised recipe bounty: English winners used 959-993
# characters, so aim for 950-990 (a soft warning, never a failure).
TARGET_MIN_CHARS = 950
TARGET_MAX_CHARS = 990


REQUIRED_MARKERS = (
    "Brown-Butter Banana Pound Cake",
    "454 g each:",
    "Cream butter+sugar",
    "Fold in flour",
    "Bake 175°C",
    "Cool 15 min",
    "Serve warm",
    "Variations:",
    "Tips:",
)


def validate(text: str) -> None:
    """Pre-write gate checks: non-empty string, 1-1000 characters, UTF-8,
    all 9 required recipe sections present, and no stray blank lines."""
    if not isinstance(text, str):
        sys.exit("error: entry is not a string")
    if not text or not text.strip():
        sys.exit("error: entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(text)} chars, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} range"
        )
    # The file must decode as UTF-8; reject anything that cannot round-trip.
    text.encode("utf-8")
    # Soft target band (see TARGET_MIN_CHARS above): warn, never fail.
    if len(text) < TARGET_MIN_CHARS or len(text) > TARGET_MAX_CHARS:
        print(
            f"warning: entry is {len(text)} chars, "
            f"outside the {TARGET_MIN_CHARS}-{TARGET_MAX_CHARS} target band",
            file=sys.stderr,
        )
    # Recipe structure: every required section marker must be present,
    # so a later edit cannot silently drop a whole section.
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            sys.exit(f"error: entry is missing required section {marker!r}")
    # No blank line at the start or end, and no two blank lines in a row.
    lines = text.split("\n")
    if not lines[0].strip() or not lines[-1].strip():
        sys.exit("error: entry starts or ends with a blank line")
    for i in range(len(lines) - 1):
        if not lines[i].strip() and not lines[i + 1].strip():
            sys.exit("error: entry has consecutive blank lines")


def verify() -> None:
    """Read-back verification: the file must contain exactly the entry
    plus one trailing newline, nothing more. Any mismatch is fatal."""
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
            content = handle.read()
    except OSError as exc:
        sys.exit(f"error: cannot read back {OUTPUT_PATH}: {exc}")
    expected = ENTRY + "\n"
    if content != expected:
        sys.exit(
            "error: read-back mismatch: "
            f"expected {expected!r}, got {content!r}"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    verify()
    print(f"wrote and verified {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
