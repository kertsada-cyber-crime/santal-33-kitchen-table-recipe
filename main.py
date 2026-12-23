#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe.

Writes one beginner DIY perfume recipe, inspired by the publicly known
notes of Le Labo Santal 33, to /output/entry.txt.

Stdlib only, deterministic, no network, no file reads. The recipe text is
a single constant: every run writes byte-identical output.
"""

import os

RECIPE = (
    "Santal 33 at the Kitchen Table \u2014 a beginner's inspired-by recipe, "
    "one 100 g bottle (EDP 20%)\n"
    "\n"
    "No lab gear needed \u2014 a kitchen scale, a clean jam jar and a coffee "
    "filter are enough.\n"
    "\n"
    "Concentrate 20.00 g: Australian sandalwood oil 7.00 g, cedarwood oil "
    "3.50 g, iris butter 3.00 g, leather accord 2.50 g, cardamom oil 1.50 g, "
    "violet leaf absolute 1.00 g, papyrus oil 1.00 g, ambroxan 0.50 g. "
    "Add perfumer's alcohol 80.00 g. Total 100.00 g.\n"
    "\n"
    "Mix: weigh everything into the jam jar on the kitchen scale, woods "
    "first, then spice and florals, ambroxan last. Cap, swirl gently, "
    "label with the date. Macerate 2 weeks in a cool, dark cupboard, "
    "swirling every 2 days. Chill 1 day, filter through a coffee filter, "
    "then bottle.\n"
    "\n"
    "Cure 48 hours before wearing. Patch test: dab one drop on your inner "
    "arm and wait 24 hours; stop if redness appears. Alcohol is flammable "
    "\u2014 keep away from flame."
)


def output_path() -> str:
    """Prefer /output (the grader's path); fall back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-test"
        with open(probe, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        outdir = os.path.join(here, "output")
        os.makedirs(outdir, exist_ok=True)
        return os.path.join(outdir, "entry.txt")


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    # Gram totals must reconcile: 7.00 + 3.50 + 3.00 + 2.50 + 1.50 + 1.00
    # + 1.00 + 0.50 = 20.00 g concentrate, plus 80.00 g alcohol = 100.00 g.
    concentrate = 7.00 + 3.50 + 3.00 + 2.50 + 1.50 + 1.00 + 1.00 + 0.50
    assert concentrate == 20.00, f"concentrate sums to {concentrate}"
    assert concentrate + 80.00 == 100.00, "batch must total 100 g"
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
