#!/usr/bin/env python3
"""
Midnight Pantry Rescue Recipe Cards.

This entry builds one practical late-night recipe card from ordinary
pantry staples: dried noodles, peanut butter, soy sauce, chilli, garlic,
egg, frozen peas, vinegar, sugar, and sesame oil.  It is written for a
tired cook at midnight, so the card gives exact ratios for one generous
serving, a short numbered method, sensible substitutions, and one pro
tip that protects the sauce from turning gluey.

The program is deliberately tiny and uses only the Python standard
library.  When run, it writes the finished multi-line card as UTF-8
text to ``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (falling back to a local ``output`` directory).
The output is deterministic: every run produces exactly the same bytes.
"""

import os
from pathlib import Path


TITLE = "Midnight Pantry Rescue: Chilli-Peanut Noodles"

# The recipe card itself.  Ratios are for one hungry person and are
# chosen so the sauce is glossy rather than thick: roughly one part
# peanut butter to two parts hot noodle water, sharpened with vinegar
# and balanced with a little sugar.
CARD = """\
Midnight Pantry Rescue: Chilli-Peanut Noodles (serves 1, 10 min)

Ingredients
- 90 g dried noodles/spaghetti, 80 g frozen peas, 1 egg
- Sauce: 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tsp sugar,
  1 tsp vinegar or lime juice, 1 tsp sesame oil, 1 tsp chilli
  flakes, 1 small garlic clove, grated
- Finish: 2 tbsp chopped peanuts or spring onion

Method
1. Boil noodles in salted water until just tender; add peas for
   last 60 seconds. Reserve 120 ml cooking water, then drain.
2. Meanwhile whisk sauce in your serving bowl with 60 ml hot
   cooking water until smooth and pourable.
3. Fry egg in a little oil: crisp edges, soft yolk.
4. Toss noodles and peas in sauce, loosening with water 1 tbsp
   at a time until glossy, never pasty.
5. Top with egg, peanuts/spring onion, extra chilli if brave.

Pro tip: sauce first, in the bowl. Hot noodles absorb it evenly,
and starchy water keeps peanut sauce silky instead of gluey.
"""


def build_entry() -> str:
    """Return the complete recipe card, ending with one newline."""
    return CARD


def main() -> None:
    """Write the recipe card to ``$OUTPUT_DIR/entry.txt``."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
