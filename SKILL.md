---
name: red-hat-html-presentation
description: >-
  Red Hat branded HTML slideshow template and component library.
  Use this skill whenever asked to create a Red Hat presentation, deck, report,
  or slideshow. Produces a single self-contained .html file — no build tools,
  no dependencies beyond Google Fonts. Layout language matches Red Hat Standard
  (open titles, metric strips, split title/ask slides).
tags:
  - redhat
  - presentation
  - html
  - slide-design
  - red-hat-standard
---

# Red Hat HTML Presentation — Agent Skill

> **Read this file completely before generating or editing any Red Hat presentation.**
> The canonical format is a **single `.html` file**. Never produce a PPTX unless explicitly asked.
> **Default layout language:** Red Hat Standard (see `template/rh-standard-styles.css`).

---

## 1. Brand Authority

**Digital UI golden source:** Red Hat Design System — `skills/rhds/SKILL.md` and https://github.com/RedHat-UX/red-hat-design-system ([ux.redhat.com](https://ux.redhat.com)).

**Condensed agent values** (colour, fonts, a11y, print shorthand) live in `.cursor/rules/branding.mdc`. Do not invent conflicting brand constants.

**Color:** `skills/red-hat-color/SKILL.md` + `references/palette.yaml` — [brand color standards](https://www.redhat.com/en/about/brand/standards/color).  
**Icons (concepts):** auto-pick via `skills/red-hat-icons/SKILL.md`.  
**Product logos / product technology icons:** `skills/red-hat-logo/SKILL.md` + `skills/red-hat-logo/references/product-catalog.yaml` + `assets/product-brand/`.  
**Logos / trademarks (Logo A, OIL):** `skills/red-hat-logo/SKILL.md`.  
**AI features:** `skills/rh-ai-guidelines/SKILL.md`.

Key points for presentations:
- Brand reds: red-50 `#ee0000`, red-60 `#a60000`, red-70 `#5f0000` — never use red for negative/error; prefer brand tokens over inventing hexes.
- Body text uses 'Red Hat Text'; headings use 'Red Hat Display'.
- UX Black is `#151515`, not `#000000`.
- Sentence case for all headlines.
- Named products (OpenShift, Ansible, RHEL, …): use `product-catalog.yaml` technology icons/logos — **never** substitute `@rhds/icons` pictograms (`kubernetes-pod` is not OpenShift).
- Generic concept icons: https://github.com/RedHat-UX/red-hat-icons — follow `skills/red-hat-icons/SKILL.md`; inline the SVG.
- Logos: Logo A as corner chrome on content slides; clear space; never stretch/recolour/AI-generate — see `skills/red-hat-logo/SKILL.md`. **Do not add an Open Innovation Labs footer unless the user explicitly asks for it.**
- Missing product marks: Brand Portal → official `redhat.com/rhdc/managed-files` URL from catalog → ask user. Never scrape Google Images.
- Print blocks require `print-color-adjust: exact`.

Conflict order: Brand logo standards (logos) → RHDS (digital UI) → branding rule → this skill (layout only). For presentation layout, this skill wins; for brand values, branding/RHDS/logo skills win.

---

## 2. Quick-Start Protocol

When asked to create a Red Hat presentation:

1. **Copy** `template/base-presentation.html` as the starting skeleton (or paste CSS from `template/rh-standard-styles.css`).
2. **Replace** placeholder content slide by slide with real content.
3. **Pick components** from `references/html-elements/` for each slide's content type.
4. **Logo rule**: follow `skills/red-hat-logo/SKILL.md`. Content slides use inline SVG **Logo A** in `.slide-top` (from `assets/logos/RedHat-logo-inline.svg`). Preserve aspect ratio; never stretch, recolour, or AI-generate logos. **Open Innovation Labs footer is opt-in only.**
5. **Output**: a single `.html` file named `<topic>-<date>.html` (e.g. `1to1-23-jun-26.html`).

Reference fidelity deck: `test/taco-initiative-10-aug-26.html`.

---

## 3. Presentation-Specific Constants

| Property | Value |
|----------|-------|
| Light grey (cards / table headers) | `#f5f5f5` |
| Dark grey (secondary text) | `#595959` |
| Caption grey | `#999999` |
| Deep red (visual panels) | `#5F0000` |
| Slide aspect ratio | 16:9 (max 1400 × 900px) |
| Font stack fallback | `'Red Hat Display', 'Red Hat Text', 'Helvetica Neue', Arial, sans-serif` |

---

## 4. HTML File Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title><!-- Deck title --></title>
  <!-- Google Fonts: Red Hat Display / Text / Mono -->
  <style>/* === PASTE FULL CSS FROM rh-standard-styles.css === */</style>
</head>
<body>
  <div class="progress-bar" id="progressBar"></div>
  <div class="presentation-container">
    <div class="deck-container">

      <!-- SLIDE 1: TITLE SPLIT -->
      <div class="slide active title-slide"> ... </div>

      <!-- CONTENT SLIDES -->
      <div class="slide"> ... </div>

      <!-- LAST: ASK / CLOSING -->
      <div class="slide title-slide is-ask"> ... </div>

    </div>
  </div>
  <!-- navigation + nav JS from base-presentation.html -->
</body>
</html>
```

---

## 5. Slide Types Reference

| Slide Type | CSS Class(es) | When to Use |
|-----------|---------------|-------------|
| Title (split) | `.slide.title-slide` + `.title-visual` + `.title-copy` | Opening slide; visual left, copy right |
| Ask (TITLE_1) | `.slide.title-slide.is-ask` | Red band + white footer, social column, left ticks |
| Thank you | `.slide.title-slide.is-thankyou` | Same TITLE_1 shell as ask |
| Content (standard) | `.slide` + `.slide-top` + `.slide-title` + `.title-accent` | Default information slide |
| Agenda / bullet list | `.content-list` (+ `.is-centered` title) | Agenda, problem lists, next steps |
| Metric strip | `.metric-strip` + `.metric-item` | KPIs with vertical hairline dividers (default) |
| Metric cards (legacy) | `.metric-grid` + `.metric-card` | Only if user asks for card style |
| Two-column | `.two-col` + `.col` + `.col-title` | Comparisons, before/after |
| Pillar cards | `.pillar-grid` + `.pillar-card` | 3–4 equal foundations / themes |
| Stop / Step grid | `.stops-grid` + `.stop-card` | Numbered journey stages |
| Quote feature | `.quote-feature` | Single testimonial with visual |
| Quote grid (legacy) | `.quote-grid` + `.quote` | Many short feedback quotes |
| Recommendations | `.rec-grid` + `.rec-card` | Action items |
| Tech tile grid | `.tech-grid` + `.tech-tile` | Product/solution portfolio |
| Data table | `.leads-table` | Tabular options / comparisons |
| Bar chart | `.bar-chart` | Category percentages |
| Challenge list | `.challenge-list` | Pain points with emphasis labels |
| Dark contrast panel | `.dark-panel` | Problem/solution dark callout |

Detailed markup: `references/html-elements/`.

---

## 6. Standard Content Slide Pattern

Every content slide includes **two small vertical red ticks** (top-left + bottom-left), confidential top-right, and Logo A bottom-right.

```html
<div class="slide">
  <div class="rh-ticks" aria-hidden="true"></div>
  <div class="confidential">Update <strong>confidential</strong> designator here</div>
  <h1 class="slide-title">Slide title here</h1>
  <div class="title-accent"></div><!-- optional; omit on centered agenda titles -->
  <div class="slide-content">
    <!-- component markup -->
  </div>
  <div class="slide-footer">
    <span class="version">Version number here V00000</span>
    <!-- Logo A inline SVG -->
  </div>
</div>
```

**Agenda / list with icon** (CUSTOM_4_17):

```html
<h1 class="slide-title is-centered">Agenda</h1>
<div class="slide-content">
  <div class="agenda-layout">
    <ul class="content-list is-bullets is-loose">
      <li><strong>Topic:</strong> Framing line</li>
    </ul>
    <div class="slide-icon"><!-- data-URI or inline SVG --></div>
  </div>
</div>
```

**Rules**:
- Do **not** use the retired `.slide-header` bar.
- Always include `.rh-ticks` on content slides.
- Agenda: centered title, **red disc bullets** (`.is-bullets`), one icon on the right — no `.title-accent`.
- Open content (metrics/pillars): left title + optional short `.title-accent`.
- **No OIL footer by default.**

---

## 7. Title Slide (dark left rail) + Ask

```html
<div class="slide active title-slide">
  <div class="confidential">Update <strong>confidential</strong> designator here</div>
  <div class="title-rail" aria-hidden="true"><span class="title-rail-accent"></span></div>
  <div class="title-copy">
    <h1 class="main-title">Presentation title</h1>
    <p class="subtitle">Subtitle</p>
  </div>
  <div class="slide-footer"><!-- Logo A --></div>
</div>
```

- Opening: left rail `#292929` (~7.23% width) with short red accent at the bottom of the rail; main title `#EE0000`.
- Ask / thank-you (TITLE_1): **red band (~86%)** + **white footer (~14%)**, white title/body left, social links right, Logo A in the white footer, `.rh-ticks` on the left.
- Opening rail titles hide `.rh-ticks`; ask/thank-you keep them.

---

## 8. Assets in This Skill

| File | Use |
|------|-----|
| `.cursor/rules/branding.mdc` | Condensed brand shorthand |
| `skills/rhds/SKILL.md` | Golden digital design system |
| `skills/red-hat-color/SKILL.md` | Brand color palette, semantics, a11y |
| `skills/red-hat-color/references/palette.yaml` | Full brand swatch tokens |
| `skills/red-hat-logo/SKILL.md` | Logo / trademark standards |
| `skills/rh-ai-guidelines/SKILL.md` | AI UX language |
| `skills/red-hat-icons/SKILL.md` | Icon set selection |
| `assets/logos/RedHat-logo-inline.svg` | Source for inline Logo A |
| `assets/product-brand/` | Product logos + technology icons (Brand Portal / official managed-files) |
| `skills/red-hat-logo/references/product-catalog.yaml` | Product keyword → logo/tech-icon map |
| `template/rh-standard-styles.css` | Canonical CSS (paste into decks) |
| `template/base-presentation.html` | Starting skeleton |
| `template/component-library.html` | Live demo of components |
| `references/html-elements/*.yaml` | Per-component markup + constraints |
| `test/taco-initiative-10-aug-26.html` | RH Standard fidelity reference |
| `references/rh-standard-layouts.yaml` | OOXML-derived layout geometry (title rail, chrome, placeholders) |
| `references/rh-standard-layouts/xml/` | Source layout/master/theme XML from the Standard PPTX |
| `assets/rh-standard/` | Logos, icons, photos extracted from the Standard PPTX |

---

## 9. Confidentiality Designator

On title slides:

```html
<div class="confidential">CONFIDENTIAL — Red Hat associates only</div>
```

On content slides, optional text in `.slide-top` (right side).

---

## 10. Print / PDF Export

1. Open in **Chrome** or **Edge** (Safari strips backgrounds).
2. `Ctrl+P` / `Cmd+P` → Save as PDF → Landscape, Margins: None, Background graphics: On.
3. Include the full `@media print` block from `template/rh-standard-styles.css`.

See `references/html-elements/print-guide.yaml`.

---

## 11. Generating a New Deck — Checklist

- [ ] Start from `template/base-presentation.html` / `rh-standard-styles.css`
- [ ] Set `<title>` to the deck name
- [ ] Slide 1: title **split** (visual + copy), sentence case
- [ ] Slide 2: agenda with centered title when deck has 5+ slides
- [ ] Content slides: `.slide-top` logo + `.slide-title` + `.title-accent`
- [ ] KPIs use `.metric-strip` (not cards) unless asked otherwise
- [ ] Last slide: `.title-slide.is-ask` or `.title-slide.is-thankyou` (full-bleed red)
- [ ] Red Hat Display for headings, Red Hat Text for body
- [ ] UX Black `#151515` (not `#000000`)
- [ ] Sentence case on all headlines
- [ ] No external image dependencies at runtime (inline SVG or data URIs)
- [ ] Logos follow `skills/red-hat-logo`
- [ ] No OIL footer unless explicitly requested
- [ ] Icons follow `skills/red-hat-icons/SKILL.md`
- [ ] Full `@media print` block included
- [ ] Nav JS auto-detects slide count

---

## 12. PPTX Reference (legacy)

Original Red Hat Standard PPTX element constraints remain in:
- `references/elements/` — per-element PPTX constraints
- `references/sections/` — section-level PPTX narrative patterns

Use only when the user explicitly requests a PowerPoint file. Prefer `references/html-elements/` for HTML decks.
