"""Midnight Pantry Rescue Recipe Cards.

Chosen from four concepts (sardine spaghetti, chickpea egg skillet,
peanut noodles, black bean quesadilla) and judged against the kit
criteria in order: true pantry staples, exact ratios, one-pass
clarity, midnight flavour, economy.
Revision 2 (real quality round): every quantity is now exact
(pasta:water:salt, drained tin weight, oil split 15ml + 15ml),
each step carries a time and a visual cue (golden, brick-red,
glossy), pasta water goes in 80ml first with the rest only if dry,
half the sardines mash into the sauce while half stay in chunks,
lemon goes in off the heat, and the pro tip is the non-obvious
crumbs-first-in-sardine-oil move instead of generic crunch advice.
Final card: 868 characters, inside the 600-950 target and the
1000-character gate.
"""

ENTRY = """MIDNIGHT SARDINE SPAGHETTI — 1 bowl, 12 min, no shopping
Need: 100g spaghetti; 1.5L water + 10g salt; 1 tin sardines in oil, 120g (85g drained, keep 30ml oil); 30g tomato paste; 6g garlic, sliced; 1g chili flakes; 30g stale-bread crumbs; 10ml lemon juice.
1. Boil pasta 1 min less than the packet; reserve 120ml pasta water.
2. Medium heat: fry crumbs in 15ml sardine oil 2 min, until golden. Tip out.
3. Same pan, remaining 15ml oil: garlic, chili and tomato paste 90 sec, stirring, until brick-red and sweet-smelling.
4. Add sardines; mash half into the sauce, leave half in chunks. Warm 60 sec.
5. Add pasta + 80ml pasta water; toss 60 sec until glossy, adding the rest only if dry. Off the heat: lemon, taste for salt.
Eat from the pan, crumbs on top.
Pro tip: fry the crumbs first in sardine oil — stale bread becomes the crunch, and the pan is already seasoned.
"""

GATE_MAX = 1000


def emit(text):
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-1000 character gate")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    emit(ENTRY)
