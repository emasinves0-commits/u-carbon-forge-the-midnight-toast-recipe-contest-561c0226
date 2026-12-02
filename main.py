#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — make.fun entry.

Writes one short toast recipe (one slice of bread, at most four pantry
ingredients, quantities and ordered steps, 1-600 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

The recipe is a fixed, hand-written entry: the contest is judged on the
text itself, so the program's job is to deliver it byte-exact — and to
refuse to ship anything that would fail the gate.
"""

import os
import sys

# The entry: a caramel-shell toast. The twist is technique, not exotic
# ingredients — sugar pressed onto buttered brioche and melted in a dry
# pan sets into a shell that shatters, with a visual doneness cue and a
# rescue step so a first-time cook cannot miss.
ENTRY = (
    "Midnight Brûlée Toast. One thick slice of brioche, 1 tablespoon "
    "butter, 2 teaspoons sugar, a pinch of flaky salt. Butter both "
    "sides edge to edge and press the sugar over one side — the butter "
    "grips it, so nothing scatters and nothing can seize. Lay it "
    "sugar-side down in a dry nonstick pan on medium heat and watch: "
    "the sugar melts itself, no torch, no stirring. Peek at 60 "
    "seconds: amber and bubbling at edges means done, pale means 20 "
    "seconds more. Flip 30 seconds, rest 20, scatter the salt. Eat it "
    "at the counter while the caramel shell crackles and shatters "
    "like thin glass over custardy crumb."
)

# Gate limits from the contest rules: UTF-8 text, 1-600 characters.
MAX_CHARS = 600
# Contest brief: one slice of bread plus at most four pantry ingredients.
MAX_INGREDIENTS = 4
INGREDIENTS = ("butter", "sugar", "flaky salt")


def check_gate(text: str) -> None:
    """Fail loudly rather than submit an entry the gate would refuse."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if len(INGREDIENTS) > MAX_INGREDIENTS:
        raise ValueError("recipe names more than four pantry ingredients")
    for name in INGREDIENTS:
        if name not in text.lower():
            raise ValueError(f"ingredient {name!r} is listed but never used in the recipe")
    if "one thick slice" not in text.lower():
        raise ValueError("recipe must name its single slice of bread")


def main() -> int:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
