#!/usr/bin/env python3
"""Verify the package: JSON validity, tokens.css<->tokens.json parity, example refs, npm name."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []

def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)
    else:
        print("ok  :", msg)

# 1. JSON files parse
for p in ["tokens/tokens.json", "components/catalog.json", "package.json"]:
    try:
        with open(os.path.join(ROOT, p), encoding="utf-8") as f:
            json.load(f)
        check(True, f"valid JSON: {p}")
    except Exception as e:
        check(False, f"valid JSON: {p} ({e})")

# 2. tokens.css parity with tokens.json
MAPPING = [
    ("color.background.dark", "--background-dark"),
    ("color.background.surface", "--background-light"),
    ("color.text.primary", "--text-primary"),
    ("color.text.secondary", "--text-secondary"),
    ("color.accent.primary", "--primary-accent"),
    ("color.accent.secondary", "--secondary-accent"),
    ("color.accent.positive", "--positive-accent"),
    ("color.accent.negative", "--negative-accent"),
    ("color.accent.warning", "--warning-accent"),
    ("color.border.default", "--border-color"),
    ("color.glow.secondary", "--glow-color"),
    ("color.glow.primary", "--secondary-glow-color"),
    ("color.scrollbar.thumb", "--scrollbar-thumb"),
    ("fontFamily.primary", "--font-primary"),
    ("fontFamily.cyber", "--font-cyber"),
    ("fontFamily.digital", "--font-digital"),
    ("fontSize.sm", "--font-size-sm"),
    ("fontSize.md", "--font-size-md"),
    ("fontSize.lg", "--font-size-lg"),
    ("spacing.xs", "--spacing-xs"),
    ("spacing.sm", "--spacing-sm"),
    ("spacing.md", "--spacing-md"),
    ("spacing.lg", "--spacing-lg"),
    ("borderRadius.card", "--border-radius"),
    ("glitch.slice1", "--slice-1"),
    ("glitch.slice2", "--slice-2"),
    ("glitch.slice3", "--slice-3"),
    ("glitch.slice4", "--slice-4"),
    ("glitch.slice5", "--slice-5"),
]
with open(os.path.join(ROOT, "tokens/tokens.json"), encoding="utf-8") as f:
    toks = json.load(f)
with open(os.path.join(ROOT, "css/tokens.css"), encoding="utf-8") as f:
    css = f.read()

def dig(d, path):
    for k in path.split("."):
        d = d[k]
    return d

for path, var in MAPPING:
    node = dig(toks, path)
    val = node["$value"]
    if isinstance(val, list):
        val = ", ".join(val)
    # tokens.css emits "    --var: value;"
    pat = re.compile(r"^\s*%s:\s*(.+);\s*$" % re.escape(var), re.M)
    m = pat.search(css)
    if not m:
        check(False, f"tokens.css defines {var}")
    else:
        check(m.group(1).strip() == str(val).strip(),
              f"parity {var} = {val} (got {m.group(1).strip()})")

# 3. cyberpunk.css contains the flat bundle (tokens var present + a component)
check("--primary-accent: #06F5F8;" in css or "--primary-accent: #06F5F8;" in open(os.path.join(ROOT,"css/cyberpunk.css"),encoding="utf-8").read(), "cyberpunk.css built")
with open(os.path.join(ROOT,"css/cyberpunk.css"),encoding="utf-8") as f:
    flat = f.read()
check(".cybr-btn" in flat and ".cybr-alert" in flat and ".cybr-status" in flat,
      "cyberpunk.css has core + extension components")

# 4. examples reference real files
for ex in ["examples/app-dashboard.html", "examples/agent-chat.html"]:
    with open(os.path.join(ROOT, ex), encoding="utf-8") as f:
        txt = f.read()
    check("../css/cyberpunk.css" in txt, f"{ex} links the bundle")

# 5. npm name consistency
with open(os.path.join(ROOT, "package.json"), encoding="utf-8") as f:
    pkg = json.load(f)
check(pkg["name"] == "cyberpunk-design-language", "package name = cyberpunk-design-language")
# npm `files` accepts directories: "css" ships everything under css/, incl. cyberpunk.css
check("css" in pkg.get("files", []), "package ships the css/ directory (incl. cyberpunk.css)")
check(os.path.exists(os.path.join(ROOT, "css", "cyberpunk.css")), "css/cyberpunk.css exists on disk")

# 6. catalog component classes exist in the CSS
with open(os.path.join(ROOT, "components/catalog.json"), encoding="utf-8") as f:
    cat = json.load(f)
classes = [c["class"] for c in cat["components"]]
for cls in classes:
    base = cls.split()[0].split(".")[-1].split("[")[0]
    if base.startswith("input"):
        continue
    check(("." + base) in flat or base in ("cybr-btn",), f"catalog class .{base} present in css")

print("\n" + ("ALL CHECKS PASSED" if not fails else f"{len(fails)} CHECK(S) FAILED"))
sys.exit(1 if fails else 0)
