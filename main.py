#!/usr/bin/env python3
"""Donut Duel entry: writes one gula aren brown-butter donut recipe.

Stdlib only. Deterministic: the same bytes on every run.
"""

from pathlib import Path

RECIPE = """GULA AREN BROWN-BUTTER DONUTS
Makes 8 · 2 hr 15 min · fry at 175°C

DOUGH
300g bread flour · 7g instant yeast · 40g caster sugar · 5g salt · 150ml warm milk (40°C) · 1 egg (50g) · 30g soft butter · 1 tsp vanilla

GLAZE
60g gula aren (palm sugar) · 30g butter · 40g icing sugar · 30ml milk · pinch salt

1. Whisk flour, yeast, sugar and salt. Add milk, egg and vanilla; knead 8 min until smooth.
2. Knead in the butter, 3 min, until the dough is elastic and shiny. Cover, rest 60 min until doubled.
3. Roll 1.5cm thick; flour the cutter, cut 8 rings (8cm cutter, 3cm hole). Rest 30 min until puffy.
4. Heat oil to 175°C. Fry 2 at a time, 75 s a side, until deep gold with a pale ring.
5. Drain 2 min on a rack.
6. Brown the butter 2 min until nutty; stir in gula aren, milk, icing sugar and salt until glossy.
7. Dip tops, set 10 min. Eat warm.

CHECK: a dropped donut puffs in 10 seconds and floats; if it sinks, the oil is too cool.
RESCUE: if oil drops below 170°C, wait — pale donuts soak oil.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
