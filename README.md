# Red Hat HTML Presentation Skill

An AI agent skill and asset library for generating brand-consistent Red Hat HTML presentations that match **Red Hat Standard** PPTX layouts. Produces single-file, self-contained `.html` slideshows — no build tools, no dependencies beyond Google Fonts.

---

## What this is

A **branding rule** + **skills** (read by AI agents) + a **template library** (copy-paste HTML) for Red Hat-branded presentations.

- **`.cursor/rules/branding.mdc`** — condensed brand shorthand (defers to RHDS)
- **`SKILL.md`** — HTML presentation workflow (RH Standard layouts, components, checklist)
- **`skills/rhds/`** — golden Red Hat Design System ([repo](https://github.com/RedHat-UX/red-hat-design-system) · [ux.redhat.com](https://ux.redhat.com))
- **`skills/red-hat-color/`** — brand color palette and semantics ([color standards](https://www.redhat.com/en/about/brand/standards/color))
- **`skills/red-hat-logo/`** — logo / trademark standards + product brand catalog ([logo standards](https://www.redhat.com/en/about/brand/standards/logo))
- **`skills/red-hat-icons/`** — concept icon auto-pick ([red-hat-icons](https://github.com/RedHat-UX/red-hat-icons))
- **`skills/rh-ai-guidelines/`** — AI design language (from RHDS `docs/ai-guidelines`)
- **`template/`** — canonical CSS + HTML skeleton and component library
- **`assets/`** — Logo A, RH Standard chrome assets, product brand marks

Works with:
- [Cursor](https://cursor.sh) (rule + skill)
- [Claude](https://claude.ai) (via `~/.claude/skills/`)
- [Antigravity](https://antigravity.dev) / Google IDE (via `~/.gemini/config/skills/`)

---

## Quick start

### For AI agents

Point your agent at `SKILL.md`. It defers to `.cursor/rules/branding.mdc` and the nested skills for brand values, and contains the full presentation specification — RH Standard layouts, slide types, components, logos/product marks, and print instructions.

### For humans

1. Copy `template/base-presentation.html` to your project folder.
2. Browse patterns in `template/component-library.html`.
3. Replace placeholder content slide by slide.
4. Open in Chrome and press `Cmd+P` → Save as PDF to export.

Optional: regenerate the template HTML from CSS with:

```bash
python3 scripts/build-rh-standard-html.py
```

---

## Repository structure

```
redhat-presentation-skill/
├── .cursor/rules/
│   └── branding.mdc                  # Brand values and constraints
├── SKILL.md                          # Agent instruction file — read this first
├── skills/
│   ├── rhds/                         # Golden RHDS authority
│   ├── red-hat-color/                # Brand color palette + semantics
│   ├── red-hat-logo/                 # Logo standards + product-catalog.yaml
│   ├── red-hat-icons/                # Concept icon auto-pick + catalog
│   └── rh-ai-guidelines/             # AI design language
├── assets/
│   ├── logos/                        # Logo A (inline SVG) + OIL marks
│   ├── product-brand/                # Product logos + technology icons
│   └── rh-standard/                  # Standard PPTX chrome (logos, icons, photos)
├── template/
│   ├── rh-standard-styles.css        # Canonical CSS (paste into decks)
│   ├── base-presentation.html        # Starting skeleton
│   └── component-library.html        # Living style guide
├── references/
│   ├── html-elements/                # Per-component markup + constraints
│   ├── rh-standard-layouts.yaml      # OOXML-derived layout geometry
│   └── rh-standard-layouts/xml/      # Source layout/master/theme XML
└── scripts/
    └── build-rh-standard-html.py     # Rebuild base + component-library HTML
```

---

## Brand constants

Authoritative color tokens live in `skills/red-hat-color/`. Presentation shorthand:

| Token | Value |
|-------|-------|
| Red Hat Red (red-50) | `#ee0000` |
| Deep red (red-60) | `#a60000` |
| UX Black | `#151515` |
| Light grey | `#f5f5f5` |
| Dark grey | `#595959` |
| Headings | `'Red Hat Display'` |
| Body | `'Red Hat Text'` |
| Slide size | 1400 × 900 px (16:9) |

Never use brand red for errors/danger. Prefer red-50/60/70 over invented dark-red hexes.

---

## Layout patterns (RH Standard)

| Pattern | CSS / structure | Use for |
|---------|-----------------|---------|
| Title / thank-you | `.slide.title-slide` (+ `.thank-you`) | Opening and closing — dark left rail, red band |
| Content chrome | `.slide-top` + Logo A | Every information slide |
| Agenda | Agenda list + right icon | Topic list |
| Metric strip | `.metric-strip` + `.metric-item` | KPIs |
| Pillar cards | `.pillar-grid` + `.pillar-card` | 3–4 pillars |
| Quote | `.quote-block` | Testimonials |
| Two columns | `.two-col` + `.col` | Side-by-side content |
| Data table | `.table-container` | Structured comparisons |

See `references/html-elements/` and `template/component-library.html` for markup.

---

## Logo and product marks

Follow `skills/red-hat-logo/SKILL.md` and [Red Hat logo standards](https://www.redhat.com/en/about/brand/standards/logo).

- **Slide header**: inline SVG **Logo A** from `assets/logos/RedHat-logo-inline.svg` — never stretch, recolour, or AI-generate.
- **Product names** (OpenShift, Ansible, RHEL, …): look up `skills/red-hat-logo/references/product-catalog.yaml` and embed from `assets/product-brand/` — do not substitute concept pictograms for product logos.
- **Concept icons** (agenda, metrics, problem): use `skills/red-hat-icons/` (`@rhds/icons` standard set).
- **Open Innovation Labs footer**: **off by default**. Only when the user explicitly asks — add `class="with-oil-footer"` on `<body>`.
- **Title / closing red slides**: no Red Hat wordmark in the content area (template chrome rules apply).

---

## Printing / PDF export

1. Open the `.html` file in **Chrome** or **Edge** — not Safari (it strips background colours).
2. Press `Cmd+P` → Save as PDF.
3. Set: Layout = Landscape, Margins = None, enable **Background graphics**.
4. Save — one slide per A4 landscape page.

See `references/html-elements/print-guide.yaml` and `.cursor/rules/branding.mdc` for print rules.

---

## Installing as an agent skill

### Cursor (recommended — install rule + skills)

```bash
# Branding rule (always-on brand values)
mkdir -p ~/.cursor/rules
cp .cursor/rules/branding.mdc ~/.cursor/rules/

# Presentation skill (workflow + templates)
mkdir -p ~/.cursor/skills/red-hat-html-presentation
cp -r . ~/.cursor/skills/red-hat-html-presentation/

# Nested skills
mkdir -p ~/.cursor/skills/red-hat-icons ~/.cursor/skills/red-hat-design-system \
  ~/.cursor/skills/rh-ai-guidelines ~/.cursor/skills/red-hat-logo ~/.cursor/skills/red-hat-color
cp -r skills/red-hat-icons/. ~/.cursor/skills/red-hat-icons/
cp -r skills/rhds/. ~/.cursor/skills/red-hat-design-system/
cp -r skills/rh-ai-guidelines/. ~/.cursor/skills/rh-ai-guidelines/
cp -r skills/red-hat-logo/. ~/.cursor/skills/red-hat-logo/
cp -r skills/red-hat-color/. ~/.cursor/skills/red-hat-color/
```

### Claude

```bash
cp -r . ~/.claude/skills/rh-presentation-skills
```

Claude does not load Cursor rules automatically — agents should read `.cursor/rules/branding.mdc` from the skill directory for brand values.

### Antigravity (Google IDE)

```bash
cp -r . ~/.gemini/config/skills/varkrish/rh-presentation-html
```

---

## License

MIT — see [LICENSE](LICENSE).  
Logos and product marks are Red Hat trademarks — use in accordance with [Red Hat brand guidelines](https://brand.redhat.com).
