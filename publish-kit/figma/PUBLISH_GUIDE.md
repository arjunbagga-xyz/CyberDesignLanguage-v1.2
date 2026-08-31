# Cyberpunk Design Language — Figma Library (v1.0.0)

Import-ready kit for publishing a **Figma Community** library. Every file here is
generated from the canonical `tokens/tokens.json` (W3C Design Tokens format) and
`components/catalog.json` produced by task t_31e05b5b.

## Contents
```
figma/
├─ components/     11 vector SVG mockups (one per component, Figma-importable)
│  ├─ button.svg   card.svg   input.svg   table.svg   range.svg
│  ├─ alert.svg    tabs.svg   status.svg  badge.svg   typography.svg   glitch.svg
├─ variables.json  All 23 design tokens (Color / Font / Dimension) as a Figma Variables import
├─ nodes.json      Frame tree manifest mapping each component to its SVG
├─ PUBLISH_GUIDE.md (this file)
```

The 11 components match `catalog.json` exactly:
Button (cybr-btn), Card (cybr-card), Input (cybr-input), Table (cybr-table),
Range (input[type=range]), Alert (cybr-alert), Tabs (cybr-tabs),
Status (cybr-status), Badge (cybr-badge), Typography utils, Glitch hover.

## Token coverage (variables.json)
- Color ×12: background.dark/surface, text.primary/secondary, accent.primary(cyan)/
  secondary(magenta)/positive/negative/warning, border, glow.primary/secondary
- Font ×3: family.primary (Exo 2), family.cyber (Cyberway Riders), family.digital (Digital-7)
- Dimension ×6: spacing xs/sm/md/lg, radius card/control

## How to build the library in Figma (5–10 min, ONE-TIME manual step)
Figma Community publishing is only possible **inside the Figma app** — there is no
REST endpoint for it. Steps:

1. **Create a Figma file** named "Cyberpunk Design Language".
2. **Import components**: Drag every file in `figma/components/*.svg` onto the canvas,
   OR `File ▸ Import` the folder. Figma converts SVG to editable vector nodes.
   Arrange one component per frame; name frames exactly as the SVG filenames.
3. **Load tokens**: `variables.json` is a portable token manifest. In Figma:
   `Local Variables ▸ + ▸ Import` — if your Figma build accepts the JSON shape, import
   directly. Otherwise recreate the 21 variables by hand from `variables.json` (copy
   each `name`/`value`). Bind component fills/strokes to the variables so re-skins
   propagate.
4. **Fonts**: The kit's `fonts/` folder has `Cyberway Riders.otf` (display) and
   `digital-7.ttf` (data). In Figma `File ▸ Publish styles & components` the type uses
   these families; viewers without them see fallbacks (sans-serif / monospace).
5. **Publish to Community**:
   - `File ▸ Publish to Figma Community` (requires a Figma account + accepted Community
     guidelines). Fill title "Cyberpunk Design Language", description, cover (use
     `canva/template.png`), and tags: cyberpunk, dark-mode, neon, trading, web3, dashboard.
   - Tick "Publish as a library" so consumers get the components + variables.
   - Submit. You receive a **live Community link** like
     `https://www.figma.com/community/file/<ID>` — paste it into the task's acceptance field.

## License note (carried from FONTS.md)
Code/components are MIT. The bundled display fonts (Cyberway Riders, Digital-7) are
third-party with unverified commercial licenses. Before a PAID Community feature,
confirm or swap to Orbitron / Share Tech Mono (both SIL OFL). Free distribution is fine
with the note. See `design-framework/FONTS.md`.
