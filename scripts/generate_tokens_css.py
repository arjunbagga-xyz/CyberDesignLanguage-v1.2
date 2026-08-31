#!/usr/bin/env python3
"""Generate css/tokens.css from tokens/tokens.json.

Deterministic: the path -> CSS var name mapping is explicit, so the emitted
:root block is a 1:1 mirror of the canonical token source. Run after editing
tokens.json to keep the CSS token layer in sync.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKENS = os.path.join(ROOT, "tokens", "tokens.json")
OUT = os.path.join(ROOT, "css", "tokens.css")

# path (tuple of keys) -> CSS custom property name
MAPPING = [
    (("color", "background", "dark"), "--background-dark"),
    (("color", "background", "surface"), "--background-light"),
    (("color", "text", "primary"), "--text-primary"),
    (("color", "text", "secondary"), "--text-secondary"),
    (("color", "accent", "primary"), "--primary-accent"),
    (("color", "accent", "secondary"), "--secondary-accent"),
    (("color", "accent", "positive"), "--positive-accent"),
    (("color", "accent", "negative"), "--negative-accent"),
    (("color", "accent", "warning"), "--warning-accent"),
    (("color", "border", "default"), "--border-color"),
    (("color", "glow", "secondary"), "--glow-color"),
    (("color", "glow", "primary"), "--secondary-glow-color"),
    (("color", "scrollbar", "thumb"), "--scrollbar-thumb"),
    (("fontFamily", "primary"), "--font-primary"),
    (("fontFamily", "cyber"), "--font-cyber"),
    (("fontFamily", "digital"), "--font-digital"),
    (("fontSize", "sm"), "--font-size-sm"),
    (("fontSize", "md"), "--font-size-md"),
    (("fontSize", "lg"), "--font-size-lg"),
    (("spacing", "xs"), "--spacing-xs"),
    (("spacing", "sm"), "--spacing-sm"),
    (("spacing", "md"), "--spacing-md"),
    (("spacing", "lg"), "--spacing-lg"),
    (("borderRadius", "card"), "--border-radius"),
    (("glitch", "slice1"), "--slice-1"),
    (("glitch", "slice2"), "--slice-2"),
    (("glitch", "slice3"), "--slice-3"),
    (("glitch", "slice4"), "--slice-4"),
    (("glitch", "slice5"), "--slice-5"),
]


def dig(d, path):
    for k in path:
        d = d[k]
    return d


def main():
    with open(TOKENS, "r", encoding="utf-8") as f:
        data = json.load(f)

    lines = [
        "/* Cyberpunk Design Language — token layer.",
        "   AUTO-GENERATED from tokens/tokens.json by scripts/generate_tokens_css.py.",
        "   Edit the JSON, then re-run the script. Do not hand-edit this file. */",
        "",
        ":root {",
    ]
    emitted = 0
    for path, var in MAPPING:
        node = dig(data, path)
        val = node["$value"]
        # fontFamily arrays render as a CSS font stack
        if isinstance(val, list):
            val = ", ".join(val)
        lines.append(f"    {var}: {val};")
        emitted += 1
    lines.append("}")
    lines.append("")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Wrote {OUT} with {emitted} CSS custom properties.")


if __name__ == "__main__":
    main()
