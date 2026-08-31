# Fonts — licensing status & options

The Cyberpunk Design Language ships with custom fonts. **Fonts are NOT covered by
the MIT code license** — confirm each before any paid redistribution. Status as of
v1.0.0:

| Font | File | Role | License status | Action |
|------|------|------|----------------|--------|
| **Cyberway Riders** | `fonts/Cyberway Riders.otf` | Display / headers (`--font-cyber`) | ⚠ Unverified — third-party. Confirm free-for-commercial or replace. | Verify, or swap (see below). |
| **Digital-7** | `fonts/digital-7.ttf` | Data / mono (`--font-digital`, `.font-mono`) | ⚠ Unverified — third-party (style-7.com). | Verify, or swap to Share Tech Mono. |
| **Exo 2** | (Google Fonts) | Body (`--font-primary`) | ✅ SIL Open Font License — free for commercial. | None. |

## Clean-license swap (recommended for paid sales)

If you cannot confirm the two bundled fonts, swap to Google Fonts (all SIL OFL,
commercial-safe) by editing the `@font-face` blocks at the top of
`css/universal.css`:

```css
/* replace Cyberway Riders with Orbitron */
@font-face {
  font-family: 'CyberwayRiders';                 /* keep the var name so tokens still work */
  src: url('https://fonts.gstatic.com/s/orbitron/v31/yMJMMIlzdpvBhQQL_SC3.woff2') format('woff2');
}
/* replace Digital-7 with Share Tech Mono */
@font-face {
  font-family: 'DSDigital';
  src: url('https://fonts.gstatic.com/s/sharetechmono/v11/monospace.woff2') format('woff2');
}
```

Because every component references the `--font-cyber` / `--font-digital` variables
(and the `.font-cyber` / `.font-mono` utilities), changing the `@font-face` `src`
alone re-skins the whole system — no class changes needed.

## Bundled vs. CDN

- The published npm package bundles the two OTF/TTF files as-is. If you ship the
  package commercially, you are responsible for the font license.
- For the free GitHub/npm distribution, keep the bundled files but note this file
  so buyers know the obligation.

> Decision needed from the owner before paid launch: confirm OR replace the two
> bundled fonts. Until then, treat the bundle as "code MIT, fonts BYO-license."
