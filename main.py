#!/usr/bin/env python3
"""Midnight Toast entry writer (v2).

Emits the fixed contest recipe to entry.txt inside the directory named
by MAKEFUN_OUTPUT_DIR, falling back to /output when the variable is
unset. The text is validated before anything touches disk, so a bad
edit fails the run instead of shipping a disqualified entry.
"""

import os
import sys
from pathlib import Path

# Recipe segments, joined with single spaces in delivery order.
SEGMENTS = (
    "Midnight Soy-Caramel Crackle Toast.",
    "One thick slice of sourdough, 1 tablespoon butter, 2 teaspoons",
    "brown sugar, 1 teaspoon soy sauce, 1/2 teaspoon chilli flakes.",
    "Butter edge to edge, press sugar and chilli over one side;",
    "butter grips every grain.",
    "Lay it sugar-side down in a dry nonstick pan on medium —",
    "the sugar melts itself, no stirring.",
    "Peek at 60 seconds: deep amber and bubbling means done,",
    "pale means 20 seconds more.",
    "Flip, drizzle the soy over the hot shell so it lacquers",
    "and hisses, rest 20 seconds.",
    "Bite: shell shatters like thin glass, caramel sweetness,",
    "soy salt, slow chilli warmth.",
)

RECIPE = " ".join(SEGMENTS)

# Pantry items the recipe relies on, beyond the slice itself.
PANTRY = ("butter", "brown sugar", "soy sauce", "chilli flakes")

CHAR_LIMIT = 600
PANTRY_LIMIT = 4
OUTPUT_NAME = "entry.txt"


def validate(text):
    """Raise ValueError when the recipe would break a contest rule."""
    problems = []
    if not text.strip():
        problems.append("recipe is blank")
    if len(text) > CHAR_LIMIT:
        problems.append(f"recipe runs {len(text)} characters, limit {CHAR_LIMIT}")
    if len(PANTRY) > PANTRY_LIMIT:
        problems.append("more pantry items than the brief allows")
    lowered = text.lower()
    for item in PANTRY:
        if item not in lowered:
            problems.append(f"pantry item never used: {item}")
    if "one thick slice" not in lowered:
        problems.append("the single slice of bread is not named")
    if problems:
        raise ValueError("; ".join(problems))


def deliver(text):
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / OUTPUT_NAME).write_text(text, encoding="utf-8")


def run():
    validate(RECIPE)
    deliver(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(run())
