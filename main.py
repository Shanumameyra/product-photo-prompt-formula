# SPDX-License-Identifier: MIT
"""The Product Photo Prompt Formula - make.fun entry.

Writes one reusable fill-in prompt formula plus one filled example
(under 120 words, under the 780-character gate) to /output/entry.txt.
"""
import os

ENTRY = (
    "FORMULA (swap brackets only): Studio e-commerce photo of "
    "[PRODUCT + colour/material], centred, filling 70% of square frame, "
    "[ANGLE: 45-degree three-quarter / straight-on / top-down], shot on "
    "[LENS: 85mm at f/8], lit by [LIGHTING: softbox upper-left, bounce "
    "card right], against [BACKGROUND: seamless pure-white sweep], "
    "[SHADOW: soft contact shadow beneath], [STYLE: catalogue realism, "
    "true colour, sharp detail], no hands, props, text or glare.\n"
    "EXAMPLE: Studio e-commerce photo of a sage-green matte ceramic mug, "
    "centred, filling 70% of square frame, 45-degree three-quarter view, "
    "shot on 85mm at f/8, softbox upper-left, bounce card right, seamless "
    "pure-white sweep, soft contact shadow beneath, catalogue realism, "
    "true colour, sharp glaze, no hands, props, text or glare."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
