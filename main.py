#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun program/v1 entry.

Writes one short pitch (1-600 chars) to /output/entry.txt.

Recipe behind the pitch (a whole 1 kg pizza, ~150 g protein):
  base:    400 g fat-free Greek yogurt (~40 g protein)
           + 250 g self-raising flour (~25 g protein)
  topping: 200 g grilled chicken breast (~62 g protein)
           + 120 g light mozzarella (~28 g protein)
           + tomato sauce, oregano, garlic
  bake:    220 C for 15 minutes.
  total:   ~155 g protein per kilo, ~25 g per slice (6 slices).
Pure stdlib, deterministic: the same bytes on every run.
"""

import os

PITCH = (
    "One kilo of pizza, 150 grams of protein - and it still tastes like "
    "pizza night. The base is 400 g fat-free Greek yogurt kneaded with "
    "250 g self-raising flour: soft, chewy, no yeast, no waiting. On top "
    "go 200 g grilled chicken breast, 120 g light mozzarella, and "
    "tomato sauce with oregano and garlic. Bake at 220 C for 15 minutes "
    "until the crust blisters and the cheese bubbles. That is the whole "
    "trick: yogurt and chicken do the heavy lifting, so a full kilo lands "
    "around 150 g of protein, about 25 g a slice, without a scoop of "
    "protein powder in sight. Bake it tonight; your gym bag will thank you."
)


def _output_path():
    """Where the grader reads the pitch: /output/entry.txt in the sandbox.

    Local runs can point elsewhere with OUTPUT_DIR; if the sandbox path
    is not writable we fall back to ./entry.txt so a local check still
    exercises the same write path.
    """
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, "pitch must be 1-600 chars, got %d" % len(text)
    assert text.strip(), "pitch must not be only whitespace"
    path = _output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
