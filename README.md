# Cyberpunk Design Language

A neon-cyber UI design system for **trading, Web3, dashboards, agents, and generative UI**.
Dark-first, glitch-animated, framework-agnostic CSS. Drop it in and ship.

> Beautiful by default. No build step. No framework lock-in. Works in any HTML page,
> any SPA, any agent chat surface, and any code-gen (genUI) pipeline.

---

## What's in the box

```
cyberpunk-design-language/
├─ css/
│  ├─ cyberpunk.css        ← FLAT single-file bundle (use this if you want one <link>)
│  ├─ tokens.css           ← design tokens as CSS variables (auto-generated)
│  ├─ universal.css        ← original core system (kept verbatim)
│  └─ components-extra.css ← alert / tabs / status / badge (from the demo)
├─ tokens/
│  └─ tokens.json          ← canonical tokens, W3C Design Tokens format (source of truth)
├─ components/
│  └─ catalog.json         ← machine-readable component specs (for Figma, genUI, agents)
├─ examples/
│  ├─ app-dashboard.html    ← real app surface
│  ├─ agent-chat.html       ← AI agent console surface
│  └─ genui-system-prompt.md ← paste into any code-gen agent to emit on-brand UI
├─ fonts/
│  ├─ Cyberway Riders.otf   ← display font (bundled)
│  └─ digital-7.ttf         ← data/mono font (bundled)
├─ scripts/
│  ├─ generate_tokens_css.py ← tokens.json → tokens.css
│  └─ build_css.py           ← parts → cyberpunk.css
├─ package.json
├─ LICENSE
├─ FONTS.md                 ← font licensing status + swap options
└─ CHANGELOG.md
```

---

## Install

**Option A — one file, zero setup (recommended to start)**
```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/cyberpunk-design-language/css/cyberpunk.css">
```

**Option B — npm**
```bash
npm install cyberpunk-design-language
```
```js
import 'cyberpunk-design-language/css/cyberpunk.css';
```

**Option C — local copy**
Copy `css/cyberpunk.css` next to your page and `<link>` it. Fonts are bundled;
if you host them yourself, keep the `fonts/` folder next to the CSS or override
the `@font-face` `src` paths.

---

## Use it (you do NOT need to know CSS)

Add classes. Tokens do the styling.

```html
<button class="cybr-btn action glow" data-text="EXECUTE">EXECUTE</button>

<div class="cybr-card">
  <div class="cybr-card-header">
    <h3 class="cybr-card-title font-cyber text-primary glow">MARKET DATA</h3>
  </div>
  <table class="cybr-table"><!-- ... --></table>
</div>

<input class="cybr-input" placeholder="Search Assets...">
<span class="cybr-status online">ONLINE</span>
<div class="cybr-alert error">Insufficient margin.</div>
```

Every component is documented with copy-paste HTML in **`components/catalog.json`**
and shown live in **`examples/`**.

---

## Re-skin (theming)

Everything is a CSS variable in `:root` (see `css/tokens.css`). Override any of
them in your own stylesheet — after the CDL link — and the whole system updates:

```css
:root {
  --primary-accent: #00FF9C;   /* your brand cyan-green */
  --secondary-accent: #FF2E97; /* your brand magenta    */
  --background-dark: #05060A;  /* deeper void           */
}
```

The canonical token list lives in `tokens/tokens.json` (W3C Design Tokens
Community Group format) — the single source of truth that also feeds the Figma
library and any generative-UI agent.

---

## Components

| Component | Class | Notes |
|-----------|-------|-------|
| Button | `.cybr-btn` (+ `.action`/`.toggle`/`.btn-positive`/`.btn-negative`) | signature cut-edge + glitch |
| Card | `.cybr-card` / `.cybr-card-header` / `.cybr-card-title` | glowing surface panel |
| Input | `.cybr-input` | dark fill, cyan focus glow |
| Table | `.cybr-table` | data readouts, `.font-mono` |
| Range | `input[type=range]` | neon thumb |
| Alert | `.cybr-alert` (`.info`/`.warning`/`.error`) | contextual feedback |
| Tabs | `.cybr-tabs` / `.cybr-tab` | nav strip |
| Status | `.cybr-status` (`.online`/`.syncing`/`.offline`/`.error`) | dot + label |
| Badge | `.cybr-badge` | mono tag |
| Utilities | `.font-cyber` `.font-mono` `.glow` `.text-*` `.glitch-hover` | stackable |

Full specs + examples: `components/catalog.json`.

---

## For AI agents & genUI

Building UI with an LLM? Hand it `examples/genui-system-prompt.md` — a ready
system prompt that locks the model to this exact class system and token palette,
so generated UI is on-brand without the user writing CSS. The same tokens.json
is the contract for any design-to-code pipeline.

---

## Fonts

Bundled: **Cyberway Riders** (display), **Digital-7** (data/mono). Exo 2 (body)
loads from Google Fonts. ⚠ Font licensing must be confirmed before paid
redistribution — see **`FONTS.md`** for the status and a one-line Google-Fonts
swap if you prefer a clean license.

---

## License

MIT (code/CSS). Fonts carry their own license — see `FONTS.md` and `LICENSE`.

---

## Build / regenerate

The CSS is assembled, not hand-maintained:

```bash
python3 scripts/generate_tokens_css.py   # tokens.json -> css/tokens.css
python3 scripts/build_css.py             # parts      -> css/cyberpunk.css
```

Edit `tokens/tokens.json` (the source of truth), then re-run.

---

## Acknowledgements

Designed by the CyberQuant project. This package was assembled from the original
`universal.css` + `demo.html` into a structured, multi-platform design framework.
