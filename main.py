#!/usr/bin/env python3
"""Miso-Butter Noodles with a Jammy Egg.

make.fun entry for "One Pack, One Seriously Upgraded Bowl"
(slug u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4).
Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Self-check: the sealed scorer requires 1 to 1000 characters.
"""

import os
import sys

TEXT = """MISO-BUTTER NOODLES WITH A JAMMY EGG — 1 serving, 15 min.
BROTH: 1 tbsp white miso, 15 g butter, 1 tsp soy sauce, 1 tsp sesame oil, 1 tsp chilli crisp.
PROTEIN: 100 g chicken thigh (or tofu).
VEG: 60 g mushrooms, 30 g spinach, 2 spring onions.
EGG: 1 large. TOPPINGS: chilli crisp, sesame seeds, 1 tbsp crispy garlic.
METHOD: 1. Boil water; cook egg 6.5 min, cool, peel. 2. Fry chicken 2 min on high. 3. Cook noodles 2.5 min; add mushrooms for last 1 min. 4. Stir in HALF the sachet only — miso and soy bring the salt. 5. Off heat, whisk in miso, butter, soy, sesame oil. 6. Add spinach and onions; wilt 30 sec. 7. Bowl up; top with chicken and halved egg. 8. Finish with chilli crisp, sesame, garlic.
VARIATIONS: Spicy peanut — swap miso for 1 tbsp peanut butter + juice of half a lime. Green garden (veg) — tofu, more spinach, peas.
TIPS: 1. Undercook noodles 30 sec — they finish in hot broth. 2. Serve at once — noodles left in broth go soggy. 3. Crispy toppings go on last."""


def main() -> int:
    if not 1 <= len(TEXT) <= 1000:
        print(f"entry is {len(TEXT)} chars, outside the 1-1000 gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
