---
name: red-hat-color
description: >-
  Official Red Hat brand color standards — core/secondary/auxiliary palettes,
  usage principles, semantic associations, accessibility, and don'ts.
  Use whenever choosing colors for presentations, marketing, UI, charts, or CSS.
  Source: brand.redhat.com color standards.
tags:
  - redhat
  - color
  - brand
  - palette
  - accessibility
---

# Red Hat Color Standards — Agent Skill

> **Golden source:** https://www.redhat.com/en/about/brand/standards/color  
> Full token table: `references/palette.yaml`  
> Digital UI tokens may also come from RHDS (`skills/rhds`) / PatternFly — for **brand/marketing/presentations**, this page wins when values conflict with ad-hoc hexes.

---

## 1. Brand red (non-negotiable)

- **Red Hat red = red-50 = `#ee0000`** (RGB 238, 0, 0 · Pantone 1788 C)
- Pure red — no blue or green cast.
- Commands attention: use **pops** of red-50 to identify the brand and highlight what matters — do not flood every surface.
- **Everything from Red Hat should include some Red Hat red.**
- **Never use red to represent negative / error / decrease** — use danger-orange (see §5).

---

## 2. Palette structure

| Layer | Families | Role |
|-------|----------|------|
| **Core** | red, white, black, gray | Logo-adjacent; unmistakably Red Hat |
| **Secondary (expressive)** | orange, yellow, teal, purple | Depth/energy — **only with core colors**, never alone; max **1–2** secondary families per composition |
| **Information (auxiliary)** | success-green, danger-orange, interaction-blue | Status & interactivity only — **not decorative** |
| **People (auxiliary)** | cool-tone, warm-tone | Illustrated skin tones only |

Token naming: `{family}-{step}` from light → dark (e.g. `red-10` … `red-80`). Same step ≈ similar visual weight across families.

---

## 3. How to use color (principles)

1. **Keep it simple** — restrained color, generous white space.
2. **Use red with intention** — pops, not floods.
3. **Create balance** — large areas = lightest tints, darkest shades, or subtle approved gradients; saturated values sparingly.
4. **Consider color sources** — zoom out; check where attention goes.

### Color collections (start every project with one)

| Collection | Typical backgrounds | Typical text |
|------------|---------------------|--------------|
| Core light | white, gray-10 | black, red-50 |
| Core dark | black, gray-80 | white, red-50 |
| Core red | red-10, white | black, red-50 |
| Expressive light | gray-10, red-10, white | black, purple-80, red-50 |
| Expressive dark | black, purple-80 | white, red-50 |
| Interface light | white, gray-10, gray-30 | gray-95, gray-80, interaction-blue-50, red-50 |
| Interface dark | gray-95, gray-80, gray-70 | white, gray-30, interaction-blue-20, red-50 |

**Presentations default:** Core light (content) + Core dark / red accents for title/ask bands as defined by RH Standard layouts.

---

## 4. Core tokens agents use most

| Token | Hex | Use |
|-------|-----|-----|
| red-50 | `#ee0000` | Brand accent, ticks, titles on light, key highlights |
| red-60 | `#a60000` | Darker red accent / hover pair |
| red-70 | `#5f0000` | Deep red panels / visual fields |
| red-10 | `#fce3e3` | Soft red wash backgrounds |
| white | `#ffffff` | Light backgrounds, reverse text |
| gray-10 | `#f2f2f2` | Light surfaces / cards |
| gray-60 | `#4d4d4d` | Secondary text on light |
| gray-80 | `#292929` | Dark chrome / rails |
| gray-95 | `#151515` | UX black — primary body text on light; dark UI base |
| black | `#000000` | Pure black (print / max contrast) |

Full swatches: `references/palette.yaml`.

---

## 5. Semantic associations (charts, UI, decks)

| Color | Association | Notes |
|-------|-------------|-------|
| red (red-50) | Red Hat brand | **Not** negative |
| danger-orange (`#f0561d` = danger-orange-50) | Error, decrease, failure | Destructive / down |
| orange | Caution | Non-destructive issues |
| yellow (`#ffcc17` = yellow-30) | Warning | Act to avoid harm |
| success-green (`#3d7317` = success-green-60 or `#63993d` = -50) | Success, increase | Positive / up |
| teal | General / neutral | No severity |
| interaction-blue (`#0066cc` = interaction-blue-50) | Link / interaction | Click → navigate or state change |
| purple | Info / note tip | Helpful info |
| gray | Null / unavailable | Disabled or unimportant |

---

## 6. Hard don'ts

1. Colors **outside** the Red Hat palette  
2. Flood everything with Red Hat red  
3. Forget to include Red Hat red  
4. Overuse gradients  
5. Invent new gradients (only hybrid-style handbook gradients)  
6. Ship AI-generated imagery without correcting colors to the palette  
7. Use information-palette colors as decoration  
8. Use people-palette colors except as illustration skin tones  
9. Rely on color alone for meaning (add labels/icons)  

---

## 7. Accessibility

- Informative visuals must meet **WCAG AA**:
  - Small text (≤17pt): **≥ 4.5:1**
  - Large text (≥18pt) / informative icons: **≥ 3:1**
- Examples from brand: red-50 on black ✓; red-50 on gray-80 ✗; black on red-10 ✓; black on red-60 ✗.
- Color blindness: labels + icons alongside color; vary saturation, not hue alone.
- Avoid vibration: don't pair two similarly intense saturated hues.

---

## 8. Presentations / this repo

1. Prefer CSS variables mapped to brand tokens in `template/rh-standard-styles.css`.
2. Title rail / ask bands may use gray-80 / red-50 / white per RH Standard layouts — still include brand red somewhere on branded chrome.
3. Charts: map series to palette tokens; never use red for “bad” metrics.
4. Product tech icons keep their official fills (do not recolour).
5. Conflict order: **Brand color page** (this skill) for brand/marketing hex + meaning → **RHDS/PatternFly** for product UI components → layout skill for structure only.

---

## 9. Checklist

- [ ] red-50 `#ee0000` present as intentional brand accent  
- [ ] No off-palette hexes  
- [ ] Red not used for error/decrease  
- [ ] Status colors only from information palette when semantic  
- [ ] Secondary colors ≤ 2 families; never without core  
- [ ] Contrast AA met for text/icons  
- [ ] Charts/diagrams labeled — color not sole signal  
- [ ] No AI art colors left uncorrected  
