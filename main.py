"""Write a reusable studio product-photo prompt formula to /output/entry.txt.

Gate: UTF-8 text, 1-780 characters. Brief: template + filled example,
under 120 words in all.
"""

import os

ENTRY = (
    "FORMULA: Studio photo of [product: material+color+size+hero detail], "
    "centered on [surface], against [seamless background], lit by "
    "[light: source+direction+softness], shot at [angle] with [lens/f-stop], "
    "[style], true color, sharp texture, soft shadow, square crop, product "
    "fills 75% of frame; no hands/props/text/watermark/reflections. "
    "Swap only brackets.\n"
    "EXAMPLE: Studio photo of a 90ml speckled cream stoneware espresso cup, "
    "handle right, centered on honed travertine, against seamless warm-white, "
    "lit by large softbox upper-left + white bounce card right, shot at "
    "30-degree three-quarter with 85mm f/8, minimalist premium e-commerce "
    "style, true color, sharp glaze texture, soft shadow, square crop, cup "
    "fills 75% of frame; no hands/props/text/watermark/reflections."
)


def main() -> None:
    words = len(ENTRY.split())
    assert 1 <= len(ENTRY) <= 780, f"gate: {len(ENTRY)} chars, limit 780"
    assert words < 120, f"brief: {words} words, limit under 120"
    assert ENTRY.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(f"wrote {path}: {len(ENTRY)} chars, {words} words")


if __name__ == "__main__":
    main()
