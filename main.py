"""Baccarat Rouge 540: Write the Home Recipe.

An original inspired-by blend at 15 percent: ambroxan and
amberwood carry the amber-woody spine, ethyl maltol gives the
cotton-candy sweetness, saffron and jasmine open it. Peer review
added two safety swaps, filtering before decanting and
low-atranol oakmoss, paid for by trimming the inspired-by phrase.
"""

import os

RECIPE = (
    "BR540-inspired home EDP, 10 g at 15% (original inspired-by blend). "
    "From a perfumery supplier: ambroxan/ethyl maltol crystals, "
    "amberwood/cedar/fir balsam oils, low-atranol oakmoss, jasmine, "
    "saffron absolutes. On a 0.01 g scale weigh concentrate 1.50 g: "
    "ambroxan (ambergris-like) 0.50 g, amberwood 0.28 g, ethyl maltol "
    "(sugar-cane sweetness) 0.24 g, jasmine 0.14 g, cedar 0.12 g, "
    "saffron 0.10 g, fir balsam 0.08 g, oakmoss 0.04 g. Dissolve "
    "crystals in half the perfumer's alcohol sealed in warm water "
    "(far from flame), cool, add cedar, fir, oakmoss and amberwood, "
    "then jasmine and saffron last; top up with alcohol to 10.00 g "
    "total, cap, shake 1 minute. Macerate 21 days cool/dark, shaking "
    "daily week one; rest 48h, filter, decant to spray bottle. "
    "Saffron-jasmine opens luminous, amberwood-ambroxan turns sweet "
    "and airy, fir-cedar-oakmoss dries resinous. Apply 1-2 sprays to "
    "pulse points; store sealed, cool, dark. Patch-test 24 hours; "
    "never use undiluted; keep from flame, eyes, children."
)


def check(text):
    assert 1 <= len(text) <= 1000
    assert len(text) == 987
    assert "low-atranol oakmoss" in text
    assert "rest 48h, filter, decant" in text
    assert "concentrate 1.50 g" in text
    return text


def main():
    recipe = check(RECIPE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe)


if __name__ == "__main__":
    main()
