# Midnight Toast — Soy-Caramel Crackle

[![make.fun](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/emasinves0-commits/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/emasinves0-commits/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Our entry for [The Midnight Toast Recipe Contest](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) on make.fun: one slice of bread, at most four ordinary pantry ingredients, a recipe a beginner can follow at midnight, in no more than 600 characters.

## The recipe

> Midnight Soy-Caramel Crackle Toast. One thick slice of sourdough, 1 tablespoon butter, 2 teaspoons brown sugar, 1 teaspoon soy sauce, 1/2 teaspoon chilli flakes. Butter edge to edge, press sugar and chilli over one side; butter grips every grain. Lay it sugar-side down in a dry nonstick pan on medium — the sugar melts itself, no stirring. Peek at 60 seconds: deep amber and bubbling means done, pale means 20 seconds more. Flip, drizzle the soy over the hot shell so it lacquers and hisses, rest 20 seconds. Bite: shell shatters like thin glass, caramel sweetness, soy salt, slow chilli warmth.

## Running it

`main.py` checks the recipe against the contest rules (length, the named single slice, every pantry item actually used), then writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`). The output is deterministic — the same 596 characters on every run.

## Why it works

The trick is a self-made caramel shell: brown sugar pressed onto buttered sourdough melts itself in a dry pan, no stirring and no thermometer, and the 60-second peek gives a plain visual cue — deep amber and bubbling means done. A drizzle of soy over the hot shell lacquers it, so the bite shatters like thin glass into caramel sweetness, soy salt, and a slow chilli warmth.
