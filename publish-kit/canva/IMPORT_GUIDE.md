# Cyberpunk Design Language — Canva Template (v1.0.0)

Canva-ready assets for a shareable **Canva template**. Generated from the same
canonical tokens as the Figma kit.

## Contents
```
canva/
├─ template.png     1080×1080 social promo (title + market-data card + CTA button)
├─ swatch-sheet.png 1080×810 color & type token reference sheet
├─ IMPORT_GUIDE.md  (this file)
```

Both PNGs use the exact palette and type from `tokens/tokens.json`:
background #0A0A0A / #1A1A1A, text #E6F7F7 / #A8B2B2, accents cyan #06F5F8,
magenta #F96FBA, positive #39FF14, negative #FF3131, warning #FFA500.

## How to publish a Canva template (manual step, needs a Canva account)
Canva template creation goes through **Canva Connect (OAuth)** or the Canva editor —
there is no headless endpoint an agent can call with unverified credentials.

### Option A — Canva editor (fastest, no API)
1. Log into canva.com. `Create a design ▸ Custom size` → 1080×1080.
2. `Uploads ▸ Upload media` → add `canva/template.png`. Place it as the background.
3. (Optional) `Uploads` → add `canva/swatch-sheet.png` to a second page as a brand
   reference, or keep it as a separate template.
4. Replace the placeholder copy ("DEPLOY", tickers, prices) with your real content.
   Use Canva's "Brand Kit" to save the 9 neon colors + Exo 2 / Orbitron fonts so the
   look stays on-language.
5. `Share ▸ Template link ▸ Use as template` → copy the **share link**
   (`https://www.canva.com/design/<ID>/...?...`). Paste it into the task acceptance field.

### Option B — Canva Connect API (automation)
If you later wire Canva Connect OAuth (needs a Canva developer app + user token):
- `POST /v1/designs` then `POST /v1/designs/{id}/assets` to upload `template.png`
  as the page background, then read back the template share URL. The PNGs here are
  already the correct dimensions for that flow.

## License
Same as Figma kit: MIT code/art, bundled display fonts need license confirmation for
paid use (see `design-framework/FONTS.md`). The PNG art itself is freely reusable.
