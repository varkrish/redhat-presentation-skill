---
name: red-hat-icons
description: >-
  Select and embed official Red Hat brand icons from @rhds/icons
  (RedHat-UX/red-hat-icons). Use when adding icons to Red Hat UI, HTML
  presentations, marketing content, or PatternFly/RHDS work. Prefer this
  over emoji, Font Awesome, Material, or ad-hoc SVGs.
tags:
  - redhat
  - icons
  - rhds
  - svg
  - brand
---

# Red Hat Icons — Agent Skill

> **Golden digital authority:** RHDS (`skills/rhds`) / https://ux.redhat.com.  
> This skill owns **which icon file to use** and how to inline it. RHDS owns when to use `<rh-icon>` in web apps and foundation iconography guidance.

---

## 1. Authority

- **Canonical source:** https://github.com/RedHat-UX/red-hat-icons
- **npm package:** `@rhds/icons`
- **Demo / browse:** https://red-hat-icons.netlify.app/
- **Web component:** `<rh-icon>` — https://ux.redhat.com/elements/icon/
- **Licenses:** JS/build = MIT; **icon artwork = CC BY 4.0** (attribute Red Hat)

If this skill conflicts with `.cursor/rules/branding.mdc`, the branding rule wins for colour/contrast; this skill wins for icon set selection and markup.

---

## 2. Icon sets (pick the right one)

| Set | Count (approx.) | Default size (`rh-icon`) | Use for |
|-----|-----------------|--------------------------|---------|
| `standard` | ~555 | 40px | Marketing, **presentations**, web content, infographics, diagrams — technology pictograms |
| `ui` | ~603 | 16px | App chrome, navigation, actions, form controls |
| `microns` | ~35 | 12px | Very small UI (dense tables, chips, tight toolbars) |
| `social` | ~36 | — | Social platforms (often linked) |

**Presentations default to `standard`.** Use `ui` only for slide chrome / interactive controls. Never use `standard` icons as tiny nav glyphs — they lose legibility.

---

## 3. Best practices (from RHDS guidelines)

1. **Size cap:** Icons are pictograms — keep them **≤ 100px**. Larger → use an illustration.
2. **Consistency:** Grouped icons must share the same visual size (use a fixed width/height container).
3. **Familiar meanings:** Prefer conventional metaphors (pencil = edit, X = close, magnifier = search). Do not invent clever substitutions.
4. **Not the sole control:** Icons must not be the only interactive hit target without a button/link wrapper and accessible name.
5. **Colour:** Prefer `currentColor` (or brand fill `#151515` / `#ee0000` / `#ffffff` per branding rule). Do not invent off-brand fills.
6. **No emoji / third-party icon packs** when a Red Hat icon exists for the concept.

---

## 4. How to obtain an SVG

### Option A — Local clone (preferred when available)

Look for a sibling clone or any local checkout of `RedHat-UX/red-hat-icons`:

```text
../red-hat-icons/src/{set}/{icon-name}.svg
```

Example: `../red-hat-icons/src/standard/automation.svg`

If the clone is elsewhere, resolve `src/{set}/{name}.svg` under that checkout.

### Option B — GitHub raw (no install)

```text
https://raw.githubusercontent.com/RedHat-UX/red-hat-icons/main/src/{set}/{icon-name}.svg
```

### Option C — npm (app / RHDS projects)

```bash
npm install @rhds/icons
```

```js
import automation from '@rhds/icons/standard/automation.js';
```

### Option D — RHDS web component (apps with `@rhds/elements`)

```html
<script type="module" src="@rhds/elements/rh-icon/rh-icon.js"></script>
<rh-icon set="standard" icon="automation"></rh-icon>
```

| Attribute | Values | Notes |
|-----------|--------|-------|
| `set` | `standard` \| `ui` \| `microns` \| custom | Defaults to `standard` |
| `icon` | kebab-case name | Required |
| `accessible-label` | string | Sets `role="img"`; omit when decorative |
| `loading` | `lazy` (default) \| `idle` \| `eager` | Fetch timing |

**Self-contained HTML presentations must use Option A/B and inline the SVG** — never leave a runtime npm or CDN dependency.

---

## 5. Presentation / self-contained HTML pattern

1. Look up the name in `references/icon-catalog.txt` (or browse the Netlify demo).
2. Read the SVG from the local clone or GitHub raw URL.
3. Inline it; set `fill="currentColor"` on the root `<svg>` (or leave path fills and colour via CSS `fill`).
4. Wrap in a sized container (e.g. 48–64px for slide tiles; never > 100px).
5. Keep decorative icons without text alternatives; meaningful icons need adjacent text or `aria-label`.

```html
<div class="tech-tile" style="color: #151515;">
  <!-- © Red Hat, Inc. CC-BY-4.0 — from @rhds/icons standard/automation -->
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" width="48" height="48" fill="currentColor" aria-hidden="true">
    <!-- path data from src/standard/automation.svg -->
  </svg>
  <div class="tech-name">Automation</div>
</div>
```

Include an HTML comment with set + icon name and CC-BY-4.0 attribution near inlined icons.

---

## 6. Auto-pick algorithm (required)

When slide or UI copy mentions a concept, **pick the icon automatically** — do not ask the user for icon names unless no catalog match exists.

### Steps

1. **Context → set**
   - Presentation / marketing / tech tiles → `standard`
   - Product UI chrome / buttons → `ui`
   - Dense / tiny UI → `microns`
   - Social links → `social`
2. **Extract keywords** from the **title/heading first**, then supporting copy.
3. **Match with word boundaries** (avoid `data` matching inside `database` only when intended; prefer title hits over body hits — e.g. title "Edge delivery" + body "data source" → `edge`, not `data`).
4. **Resolve** against the map below, then confirm the name exists in `references/icon-catalog.txt`.
5. **Prefer exact name matches** over fuzzy ones. Prefer the first map hit that exists in the catalog.
6. **Deduplicate** on a slide: one concept → one icon; do not reuse the same icon for unrelated tiles.
7. **Miss:** omit the icon or use adjacent text only — never invent an SVG or fall back to emoji.

### Product marks vs pictograms (read first)

If copy names a **Red Hat product** (OpenShift, Ansible Automation Platform, RHEL, Red Hat AI, …):

1. **Stop** — do **not** use this map for the product mark.
2. Resolve via `skills/red-hat-logo/references/product-catalog.yaml` and `assets/product-brand/`.
3. Use the official **technology icon** or **product logo** from that catalog.

This map is for **generic concepts only**.  
**Forbidden substitutes:** OpenShift ↛ `kubernetes-pod`; Ansible product ↛ `automation`; Red Hat AI ↛ `ai-ml`.

### Keyword → `standard` icon map (concepts only)

| Priority keywords in copy | Icon |
|---------------------------|------|
| automation, playbook *(concept — not the Ansible product mark)* | `automation` |
| hybrid cloud, hybrid | `hybrid-cloud-infrastructure` |
| kubernetes, k8s *(concept — not the OpenShift product mark)* | `kubernetes-pod` (else `container`) |
| container, cloud-native | `container` |
| ai, ml, generative, llm *(concept — not Red Hat AI product mark)* | `ai-ml` (else `ai-model`) |
| architecture, reference architecture | `architecture` |
| devops, cicd, platform engineering | `devops` |
| api, integration | `api` |
| edge | `edge` |
| security, secured, zero trust | `app-secured` or search `security-*` |
| analytics, insights | `data` |
| data (whole word; after edge) | `data` |
| cloud (generic) | `cloud` |
| red hat, brand | `hat` |

### Example

Copy: *"Containers — Cloud-native workloads on Kubernetes"*  
→ keywords `container`, `kubernetes` → icon `standard/container` (tile already covers K8s in body text; avoid two icons).

Copy: *"AI / ML readiness"*  
→ `ai-ml`.

Always inline from local clone `src/standard/{name}.svg` when available; otherwise GitHub raw URL.

---

## 7. Accessibility

- Decorative: `aria-hidden="true"` (or omit `accessible-label` on `<rh-icon>` — defaults to `role="presentation"`).
- Meaningful: provide adjacent visible text **or** `aria-label` / `accessible-label`. Never rely on colour alone.
- Interactive: wrap in `<button>` or `<a>` with an accessible name — do not make bare `<rh-icon>` clickable.

---

## 8. Checklist

- [ ] Icon auto-picked via §6 (keyword → catalog), not guessed or user-prompted
- [ ] Icon comes from RedHat-UX/red-hat-icons (correct set)
- [ ] Name verified in `references/icon-catalog.txt`
- [ ] Size ≤ 100px; grouped icons share size
- [ ] Presentations: SVG inlined (no npm/CDN runtime)
- [ ] Fill uses `currentColor` or branding-rule colours
- [ ] CC-BY-4.0 attribution comment present for inlined artwork
- [ ] A11y: decorative vs meaningful handled correctly
- [ ] No emoji / Font Awesome / Material substitutes
