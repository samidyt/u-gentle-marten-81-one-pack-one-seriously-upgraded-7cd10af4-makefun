#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl - make.fun entry.

Writes one complete instant-noodle upgrade recipe to /output/entry.txt.

Deterministic, no network, no input files: the text lives in this file.
Runs on Python 3.13 (and 3.12). The output directory defaults to /output
and can be overridden with MAKEFUN_OUTPUT_DIR for local verification.
"""

import os
from pathlib import Path

TEXT = """ONE PACK, ONE SERIOUSLY UPGRADED BOWL
Miso-Butter Noodles with a Jammy Egg
Serves 1 - 15 minutes - one pan, one bowl

One packet, one pan, fifteen minutes - and a bowl that tastes like it
came from a ramen shop, not a sachet. The trick is layering: miso and
butter deepen the broth, the egg is cooked jammy in the same water, and
everything crispy goes on last, at the table.

YOU WILL NEED

- 1 pack instant noodles (about 85 g), any flavour - keep the seasoning
  sachet
- Broth boost: 1 tablespoon white miso paste, 1 tablespoon unsalted
  butter, 1 teaspoon soy sauce, 1 teaspoon toasted sesame oil,
  1/2 teaspoon chilli crisp
- Protein: 100 g chicken thigh, thinly sliced (or 100 g firm tofu, cut
  into small cubes)
- Vegetables: 2 spring onions, 60 g mushrooms, 1 large handful baby
  spinach (about 30 g)
- Egg: 1 large egg
- Toppings: 1 teaspoon chilli crisp, 1 teaspoon toasted sesame seeds,
  1 tablespoon crispy fried garlic or shallots

METHOD

1. Boil the egg. Put 1 litre of water in a medium saucepan over high
   heat. When it boils, lower the egg in gently with a spoon and cook
   for 6 1/2 minutes at a steady medium boil. Lift it out into a bowl
   of cold water and leave it there.
2. While the egg cooks, slice the chicken thinly, slice the mushrooms,
   and slice the spring onions, keeping the white parts and the green
   tops in separate piles.
3. Build the broth. Tip out most of the water, leaving 500 ml in the
   pan. Bring it back to a rolling boil over high heat. Stir in HALF
   the seasoning sachet, the miso, the butter and the soy sauce, and
   stir for about 30 seconds until the miso has melted. Half the
   sachet is deliberate: the miso and soy sauce bring their own salt,
   so the full sachet would oversalt the bowl.
4. Add the chicken and the white parts of the spring onion. Cook for
   2 minutes over medium-high heat, stirring once.
5. Add the mushrooms and cook for 1 minute more.
6. Add the noodle block and cook for 2 1/2 minutes over medium-high
   heat, lifting and separating the strands with chopsticks or a fork.
   In the last 30 seconds, push the spinach down into the broth until
   it wilts.
7. Take the pan off the heat. Stir in the sesame oil and the
   1/2 teaspoon of chilli crisp.
8. Peel the egg and cut it in half. Tip the noodles and broth into a
   wide bowl, lay the chicken, mushrooms and spinach on top, and set
   the egg halves yolk-side up in the middle. Scatter over the
   toppings: chilli crisp, sesame seeds, crispy garlic and the green
   spring onion tops. Eat straight away.

TWO VARIATIONS

1. Spicy peanut bowl. Swap the butter for 1 tablespoon smooth peanut
   butter and add the juice of half a lime. Keep the chilli crisp and
   add an extra 1/2 teaspoon if you like heat.
2. Green garden bowl (vegetarian). Swap the chicken for the tofu, add
   a handful of frozen peas with the mushrooms, and finish with a
   squeeze of lemon and an extra spring onion.

THREE TIPS FOR A BOWL THAT STAYS RICH, BALANCED AND NOT SOGGY

1. Undercook the noodles on purpose: 2 1/2 minutes, not the 3-4 the
   packet says. They finish cooking in the hot broth on the way to
   the table, so they arrive springy, not flabby.
2. Serve the second it is built. Noodles drink broth fast - a bowl
   that waits five minutes is soggy strands in a puddle. If you must
   wait, keep the noodles and the broth in separate bowls and combine
   them at the table.
3. Crispy things go on last, never in the pot. Chilli crisp, sesame
   seeds and fried garlic stay crunchy on top; stirred into boiling
   broth they go soft in seconds."""

def main() -> None:
    # Self-check the gate before writing: 1-5000 Unicode code points,
    # and not only whitespace.
    if not 1 <= len(TEXT) <= 5000 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-5000 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
