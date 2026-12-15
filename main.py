import os
from pathlib import Path

TEXT = """SAME-FACE FORMULA
FACE verbatim: Mira: amber eyes, black blunt bob, left crescent mole; 32, oval tan freckled, eye-gap=1 eye, thick straight brows, short straight nose, full lower lip, fringe>brows.
STYLE: 85mm editorial, matte pores, ISO400 grain; palette #14424A/#D98A3D/#F2E6D0/#1C1E22.
LIGHT: soft key left 45deg 3200K; rim rear-right 5600K; fill -2EV; 4:1 contrast; catchlight 10:00.
TEMPLATE: FACE+STYLE+LIGHT+POSE=3/4 chin-level|WARDROBE=cream turtleneck|CAMERA=waist-up eye-level|SCENE=teal wall. Swap values only; new face=replace FACE.
SCENES: 1) Mira: amber eyes, black blunt bob, left crescent mole; rain market, umbrella, laughing. 2) Mira: amber eyes, black blunt bob, left crescent mole; library, book, glancing back. 3) Mira: amber eyes, black blunt bob, left crescent mole; rooftop dusk, coat, arms crossed.
CHECK fail=reroll seed only: mole her-left; eye-gap=1; shadow right; 4 hexes; grain, no plastic; 5 fingers/hand.
NEVER beautify/slim, move mole, recolor eyes, flash."""

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
