---
name: red-hat-logo
description: >-
  Official Red Hat logo standards — Logo A/B/C, clear space, colourways,
  don'ts, hat-alone, product/initiative/co-brand rules. Use whenever placing,
  sizing, or colouring a Red Hat, product, or OIL logo in UI, HTML, or
  presentations. Source: brand.redhat.com logo standards.
tags:
  - redhat
  - logo
  - brand
  - trademark
---

# Red Hat Logo Standards — Agent Skill

> **Golden source for logos/trademarks:** https://www.redhat.com/en/about/brand/standards/logo  
> Related: [Product logos](https://www.redhat.com/en/about/brand/standards/product-logos) · [Initiative logos](https://www.redhat.com/en/about/brand/standards/initiative-logos) · [Universal logos](https://www.redhat.com/en/about/brand/standards/universal-logos) · [Co-branding](https://www.redhat.com/en/about/brand/standards/co-branding/red-hat-led)

**Read this before placing any Red Hat logo.** Digital UI foundations still defer to RHDS (`skills/rhds`); **logo artwork and usage rules defer to Brand Standards.**

---

## 1. Anatomy

The Red Hat logo has two parts that must stay together as approved artwork:

1. **The hat** (fedora)  
2. **The wordmark** (“Red Hat”)

Do not scale, move, recolour, or restyle those parts independently.

---

## 2. Which logo version

| Version | Layout | When to use |
|---------|--------|-------------|
| **Logo A** | Horizontal — preferred default | Wide spaces (slide headers, web headers, most decks) |
| **Logo B** | Stacked (hat + wordmark) | More square spaces |
| **Logo C** | Stacked, small type | **Large-scale signage only** — not presentations or UI |
| **Hat alone** | Fedora only | Tiny spaces (favicon) or when Red Hat brand context is already unmistakable |

**Presentations default to Logo A** (horizontal), matching `assets/logos/RedHat-logo.svg`.

---

## 3. Clear space (required)

- Keep an empty area around the logo free of text, graphics, or other logos.
- **Minimum clear space** for Logo A/B = height of the letter **“e”** in “Red”, on all sides. More is better.
- Logo C = **2×** the height of that “e”.
- Between a **Red Hat logo** and an **initiative logo** (e.g. Open Innovation Labs): at least one “e” height of separation.
- Between co-brand partners: at least the height of the **“R”** in the Red Hat logo.

**Presentation mapping:**

- Slide header: Logo A left, title right — keep gap ≥ ~0.25× logo height (template uses `gap: 24px` with ~36–45px logo).
- **Open Innovation Labs footer: OFF by default.** Add only when the user explicitly requests an OIL / Innovation Labs footer (`body.with-oil-footer`). When enabled, place bottom-right with clear space and keep the Red Hat header logo on the same content slides.

---

## 4. Colourways / backgrounds

| Background | Logo treatment |
|------------|----------------|
| Light / white | Standard full-colour (red hat + dark wordmark) |
| Dark (`#151515` / `#1a1a1a`) | Reverse / white wordmark version |
| Red (`#ee0000` / title gradient) | One-colour **white** logo — or omit logo (preferred on title/closing slides) |
| Constrained print | Prefer **one-colour red** (hat stays red) over greying the full-colour logo |

Visibility first: place on uncluttered areas; pick the colourway with best contrast.

---

## 5. Hard don'ts (never)

From Brand Standards — agents must not:

1. Change or remove the hat band colour on the full-colour logo  
2. Add gradients, shadows, outlines, or glow  
3. Recolour to off-brand / arbitrary palette  
4. Stretch, squash, or skew  
5. Scale or move hat vs wordmark independently  
6. Convert full-colour logo to grayscale (use official one-colour assets)  
7. Place on busy / low-contrast backgrounds  
8. Use **legacy** logos or **Tux** with/without Red Hat  
9. **Generate logos or fedoras with AI**  
10. Build custom text lockups or “team logos” that mimic the trademark  
11. Use Logo C in decks/UI  
12. Drop an initiative logo (OIL, etc.) **without** a Red Hat logo nearby in the same layout  
13. Add an Open Innovation Labs footer to a deck **unless the user explicitly asked for it**  

---

## 6. Product logos & product technology icons (Brand Portal)

**Catalog (required):** `skills/red-hat-logo/references/product-catalog.yaml`  
**Assets root:** `assets/product-brand/` — see `assets/product-brand/README.md`

Product marks are **not** `@rhds/icons` pictograms.

| Need | Use |
|------|-----|
| Named Red Hat **product**, enough space (one product) | Official **product logo** from catalog (`logo_standard` / `logo_reverse`) |
| Multiple products **or** tight tiles | Official **technology icon** from catalog (`tech_icon_standard`) + full product name nearby |
| Generic concept (containers, security, edge…) | `@rhds/icons` via `skills/red-hat-icons` — only when copy is **not** naming a product |
| Team / program (e.g. Open Innovation Labs) | **Initiative / universal logo** + Red Hat logo nearby |
| Partner + Red Hat | Approved **co-brand** lockup only — balanced visual weight |

### Agent workflow (product marks)

1. Extract product keywords from title/copy (`openshift`, `ansible`, `rhel`, …).
2. Resolve against `product-catalog.yaml` (keyword → product id).
3. Choose logo vs technology icon using the table above.
4. If the file `status` is `present`, inline/embed from the catalog path (preserve aspect ratio; no recolour/stretch).
5. If `status` is `missing` (or file absent), fetch in this order only:
   1. [Brand Portal](https://www.redhat.com/en/about/brand/standards/resources) (preferred)
   2. Official `public_url` on `redhat.com/rhdc/managed-files/…` from the catalog entry
   3. **STOP** — ask the user for the Brand Portal file
6. **Never** scrape Google/Bing Images, logo dump sites, or Wikimedia guesses.
7. **Never** invent, AI-generate, or substitute forbidden `@rhds/icons` names on the product entry  
   (OpenShift ≠ `kubernetes-pod`; Ansible product ≠ `automation`).

### Seeded products (see catalog for full list + file status)

| ID | Name | Notes |
|----|------|-------|
| `openshift` | Red Hat OpenShift | Logo + tech icon |
| `rhel` | Red Hat Enterprise Linux | Logo + tech icon |
| `ansible-automation-platform` | Red Hat Ansible Automation Platform | Logo + tech icon |
| `amq` | Red Hat AMQ | Tech icon ✓; logo via Brand Portal |
| `openshift-ai`, `quay`, `odf`, `acm`, `acs`, … | Ecosystem products | See catalog |
| `lightwell` | Lightwell (RH+IBM initiative) | No mark on managed-files yet |
| `openshift-operator` | Operators (components) | **No logo** — type name + OpenShift tech icon |

Also: `openshift-virtualization`, `openshift-streams-kafka`, `threescale`, `developer-hub`, `runtimes`, `certificate-system`, `device-edge`, `red-hat-ai`.

OIL / Innovation Labs marks are **opt-in**. Do not place them on decks by default. When the user requests them, use the official initiative asset and keep a Red Hat logo nearby on the same layout.

---

## 7. Presentation skill rules (HTML decks)

1. **Content slides:** inline SVG **Logo A** in `.slide-header` from `assets/logos/RedHat-logo.svg` — never `<img src>` to an external URL.  
2. **Title / closing slides:** no header or footer logos (full-bleed red).  
3. **OIL footer:** **do not add unless the user explicitly requests** an Open Innovation Labs / OIL footer. When requested: `class="with-oil-footer"` on `<body>`; use OIL standard RGB on light slides (white on dark).  
4. **Self-contained files:** inline SVG or data-URI — preserve aspect ratio (`height` + `width: auto`).  
5. **Sizing:** logo height ~36–45px on 1400×900 slides; never larger than needed; never distort.  
6. **Trademark:** logos are Red Hat trademarks — follow Brand Standards; do not invent variants.

Canonical assets in this repo:

| File | Use |
|------|-----|
| `assets/logos/RedHat-logo.svg` | Logo A standard (headers) |
| `assets/logos/Logo-Red_Hat-Open_Innovation_Labs-A-Standard-RGB.svg` | OIL footer (light) — opt-in only |
| `assets/logos/Logo-Red_Hat-Open_Innovation_Labs-A-White-RGB.svg` | OIL on dark — opt-in only |
| `assets/product-brand/` | Product logos + technology icons (Brand Portal / official managed-files) |
| `skills/red-hat-logo/references/product-catalog.yaml` | Keyword → product asset map |

---

## 8. Checklist

- [ ] Correct version (A for decks; not C; hat-alone only if justified)  
- [ ] Official asset only — no AI-generated / redrawn logo  
- [ ] Aspect ratio preserved; no stretch  
- [ ] Clear space ≥ “e” height; if OIL footer opted in, paired with Red Hat logo on the slide  
- [ ] No OIL footer unless the user explicitly requested it  
- [ ] Correct colourway for background  
- [ ] No shadows, gradients, recolours, or legacy marks  
- [ ] Presentations: inline SVG in header; no logos on title/closing slides  
- [ ] Named products resolved via `product-catalog.yaml` (not `@rhds/icons` substitutes)  
- [ ] Missing product marks fetched from Brand Portal or official `public_url` only — never Google image scrapes  


