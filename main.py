#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe - round 2 entry.

Three original candidates drafted in this session:

1. "Midnight Patisserie Drawer" - a dry layered jar of toasted rice,
   cracked coffee, vanilla sugar, cocoa and dried orange zest, shaken
   and warmed under a lid. Rejected: a cold dry jar releases scent
   weakly, so a judge could doubt it perfumes a room at all.
2. "Amber Lobby" - caramelise the sugar FIRST, alone, then build a
   low-temperature simmer around cracked (not ground) coffee, a split
   vanilla pod, cocoa nibs, a whisper of cinnamon, pith-free orange
   peel lifted out at minute 12, and 0.5 g salt. CHOSEN: the staged
   caramel and staged orange removal are fresh, concrete balance
   controls no generic simmer pot has; every quantity and temperature
   is reproducible; the payoff is vivid and room-only safe.
3. "Library Truffle Warmer" - coffee, vanilla sugar and cardamom in a
   ceramic dish on a mug warmer. Rejected: cardamom at warmer heat
   reads medicinal and can bully vanilla, and output depends on the
   warmer model, so reproducibility is weaker than candidate 2.

Gate: /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) must be
UTF-8 text of 1 to 800 characters.
"""

import os
from pathlib import Path

ENTRY = """Amber Lobby — Caramel-First Vanilla Coffee
In a 750 ml pan, melt 12 g muscovado sugar alone over medium heat 90 seconds, until amber, smoking at the edges. Off heat, pour in 600 ml hot water (it hisses), then add 18 g coffee beans cracked coarse—not ground—1 split 12 cm vanilla pod with seeds, 3 g cocoa nibs, 1 g cinnamon quill, 4 g orange peel, no white pith, and 0.5 g sea salt.
Hold at 80–85°C, lid ajar 1 cm, 20 minutes; never boil. Top up 100 ml water at minute 10; lift out the orange at minute 12, before it turns to marmalade. Room scent only: never drink or put on skin; discard when cool.
First dark roast, then vanilla custard and toffee, orange oil brightening the finish like a hotel lobby at dawn—rich, never syrupy: cracked beans and salt keep sweetness in check.
"""


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry is {len(text)} characters"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
