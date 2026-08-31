#!/usr/bin/env python3
"""Build the flat, single-file css/cyberpunk.css by concatenating the token
layer + the original system + extension components. Deterministic and in sync
with every source file. Re-run after editing any CSS part."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = [
    os.path.join(ROOT, "css", "tokens.css"),
    os.path.join(ROOT, "css", "universal.css"),
    os.path.join(ROOT, "css", "components-extra.css"),
]
OUT = os.path.join(ROOT, "css", "cyberpunk.css")

HEADER = (
    "/* Cyberpunk Design Language — flat single-file bundle.\n"
    "   AUTO-BUILT by scripts/build_css.py from: tokens.css + universal.css + components-extra.css.\n"
    "   Drop this one file in and you have the whole system.\n"
    "   Prefer the modular files (css/tokens.css, css/universal.css, css/components-extra.css)\n"
    "   if you want to import only what you need. */\n"
)

def main():
    chunks = [HEADER]
    for p in PARTS:
        with open(p, "r", encoding="utf-8") as f:
            chunks.append(f.read().rstrip("\n"))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n\n".join(chunks) + "\n")
    total = sum(len(c) for c in chunks)
    print(f"Wrote {OUT} ({total} bytes) from {len(PARTS)} parts.")

if __name__ == "__main__":
    main()
