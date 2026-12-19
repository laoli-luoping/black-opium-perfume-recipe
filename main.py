#!/usr/bin/env python3
"""Entry for the Inspired-by Black Opium Recipe contest (<=1000 chars).

An original coffee-vanilla-jasmine blend in the Black Opium style:
every ingredient weighed in grams, macerated 3-4 weeks in the dark,
chilled and filtered, patch-tested before first wear.
"""
import os

ENTRY = """Inspired-by Black Opium (my own blend, 30 ml spray)

You need: 24 g perfumer's alcohol (96%), 0.8 g black coffee CO2 extract, 1.0 g vanilla oleoresin, 0.6 g jasmine absolute (10%), 0.4 g orange blossom absolute (10%), 0.5 g pear accord (10%), 0.2 g pink pepper oil, 0.5 g patchouli oil, 0.4 g cedarwood oil, 0.6 g distilled water.

Steps:
1. Stir coffee, vanilla, patchouli and cedar into the alcohol; rest 10 minutes.
2. Add jasmine, orange blossom, pear and pink pepper; swirl gently.
3. Add water drop by drop, shaking between drops.
4. Macerate 3-4 weeks in the dark, shaking every 2 days.
5. Chill 24 hours, filter through coffee paper, bottle.

Scent: coffee and vanilla over jasmine and orange blossom, pear and pink-pepper sparkle on patchouli-cedar — inspired by the public Black Opium notes, but my original formula.

Safety: patch-test on the inner elbow for 24 hours; stop if redness or itching occurs. Keep from children, eyes and broken skin; never spray near flame."""
LIMIT = 1000  # gate: 1..1000 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
