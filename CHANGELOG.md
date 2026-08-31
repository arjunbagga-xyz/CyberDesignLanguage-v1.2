# Changelog

## 1.0.0 — 2026-08-31
Initial structured release of the Cyberpunk Design Language as a plug-and-play
design framework.

### Added
- `tokens/tokens.json` — canonical design tokens in W3C Design Tokens format
  (color, typography, spacing, radii, shadow, glitch). Source of truth.
- `css/tokens.css` — the tokens exposed as CSS custom properties (auto-generated
  from `tokens.json` via `scripts/generate_tokens_css.py`).
- `css/universal.css` — the original core system, kept verbatim.
- `css/components-extra.css` — components that lived only in the demo
  (`.cybr-alert`, `.cybr-tabs`/`.cybr-tab`, `.cybr-status`, `.cybr-badge`).
- `css/cyberpunk.css` — flat single-file bundle (tokens + system + extras),
  auto-built via `scripts/build_css.py`.
- `components/catalog.json` — machine-readable component specs (class contract,
  variants, token refs) for Figma import and genUI agents.
- `examples/app-dashboard.html` — app surface example.
- `examples/agent-chat.html` — AI agent console surface example.
- `examples/genui-system-prompt.md` — system prompt to lock any code-gen agent
  to the CDL class system.
- `fonts/` — Cyberway Riders.otf + digital-7.ttf (bundled).
- `package.json` (npm-ready), `LICENSE` (MIT), `FONTS.md`, `README.md`.

### Notes
- Two orphan font files in the source (`digital_counter_7.ttf`, `DS-DIGI.TTF`)
  are intentionally NOT bundled — they were unused by the CSS.
- Font licensing for the two bundled fonts is unverified; see `FONTS.md`.
