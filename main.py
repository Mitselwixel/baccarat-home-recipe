import os

ENTRY = """Inspired-by home blend (not the commercial formula) for a 10ml spray.
From a perfumery supplier: 10% dilutions in DPG/ethanol of ambroxan, ethyl maltol (sugar-cane sweetness), jasmine absolute, fir balsam, oakmoss; saffron, amberwood and ambergris accords; Atlas cedarwood oil; perfumer's alcohol (or 190-proof ethanol), 10ml glass atomizer, pipettes.
Concentrate, ~40 drops (20 drops≈1ml): ambroxan 12, amberwood 8, ethyl maltol 6, saffron 3, jasmine 3, cedar 3, fir balsam 2, ambergris 2, oakmoss 1.
Base first (ambroxan, ambergris, oakmoss, cedar, fir), then amberwood/ethyl maltol, saffron/jasmine last. Cap, roll gently, rest 7 days dark.
Dilute 2ml concentrate + 8ml alcohol (20%). Macerate 3-4 weeks cool/dark, shaking every few days; sharp-sweet turns warm amber-woody.
Patch-test first (oakmoss/jasmine can irritate); away from flame/eyes. Store upright, no sun/heat. Wear 1-2 sprays on pulse points; tweak drops only after week 4.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
