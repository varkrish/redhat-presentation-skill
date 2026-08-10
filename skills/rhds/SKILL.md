---
name: red-hat-design-system
description: >-
  Golden source for Red Hat digital design — RHDS foundations, tokens, web
  components (@rhds/elements), patterns, and theming from
  RedHat-UX/red-hat-design-system / ux.redhat.com. Use when building Red Hat
  web UI, choosing components, tokens, foundations, or resolving conflicts
  with local branding rules. Defers presentation HTML decks to the presentation
  skill; defers icon SVGs to red-hat-icons; defers AI UX to rh-ai-guidelines.
tags:
  - redhat
  - rhds
  - design-system
  - web-components
  - tokens
---

# Red Hat Design System (RHDS) — Golden Authority

> **This is the golden source** for Red Hat digital product and web experience design.
> Upstream: https://github.com/RedHat-UX/red-hat-design-system  
> Docs site: https://ux.redhat.com  
> npm: `@rhds/elements`, `@rhds/tokens`, `@rhds/icons`

**Local clone (preferred):** sibling `../red-hat-design-system` relative to this skill repo (or any path you choose — do not assume a fixed home directory).

```bash
git clone --recurse-submodules https://github.com/RedHat-UX/red-hat-design-system.git
```

---

## 1. Authority hierarchy

When guidance conflicts, resolve in this order:

1. **RHDS** (this skill + local clone / ux.redhat.com) — digital UI, tokens, components, foundations
2. **Brand standards** (brand.redhat.com) — logo, trademarks — see `skills/red-hat-logo`
3. **`.cursor/rules/branding.mdc`** — condensed agent shorthand; must not contradict RHDS or logo standards
4. **Presentation skill** (`SKILL.md`) — HTML slideshow layout only
5. **red-hat-icons skill** — which SVG / set to inline
6. **rh-ai-guidelines skill** — AI-specific UX (sparkles, notices, chatbots)

PatternFly (`patternfly.org`) governs **product application UI** patterns; RHDS governs **branded web / marketing digital**. Prefer RHDS tokens and elements for redhat.com-class experiences; prefer PatternFly for console/app chrome unless the project already uses RHDS.

---

## 2. What lives where in the clone

| Path | Use for |
|------|---------|
| `docs/foundations/` | Color, typography, spacing, grid, iconography, interactions |
| `docs/patterns/` | Card, CTA, form, alert, accordion, tile, … |
| `docs/theming/` | Themes, color palettes, customization |
| `docs/elements/` | Element docs mirroring `elements/` |
| `elements/rh-*` | Web component source (`@rhds/elements`) |
| `docs/ai-guidelines/` | AI design language (submodule) → also packaged as `skills/rh-ai-guidelines` |
| `lib/` | Shared libraries / tokens integration |

---

## 3. Foundations agents must follow

### Typography
- **Headings:** Red Hat Display  
- **Body:** Red Hat Text  
- **Code:** Red Hat Mono  
Source: `docs/foundations/typography/`

### Color
- Use **design tokens** (`@rhds/tokens`, CSS `--rh-*`), not one-off hex, in product/web UI.
- Brand red (`#ee0000`) is identity — not for error/danger.
- Crayon tokens = raw values; semantic tokens = usage intent.
Source: `docs/foundations/color/` · tokens: https://ux.redhat.com (Tokens section)

### Spacing / grid
- Prefer `--rh-space-*` scale (4, 8, 16, 24, 32, 48, 64, 80…).
Source: `docs/foundations/spacing/`, `docs/foundations/grid/`

### Iconography
- Official icons: `@rhds/icons` / RedHat-UX/red-hat-icons.
- In apps use `<rh-icon set="…" icon="…">`.
- For self-contained HTML decks, follow `skills/red-hat-icons` (inline SVG).
Source: `docs/foundations/iconography/` · Element: `elements/rh-icon`

---

## 4. Web components (default for RHDS apps)

Prefer RHDS elements over reinventing UI:

```html
<script type="module">
  import '@rhds/elements/rh-card/rh-card.js';
  import '@rhds/elements/rh-cta/rh-cta.js';
  import '@rhds/elements/rh-icon/rh-icon.js';
</script>

<rh-card>
  <h2 slot="heading">Heading</h2>
  <p>Body copy in Red Hat Text.</p>
  <rh-cta slot="footer"><a href="…">Get started</a></rh-cta>
</rh-card>
```

Browse `elements/` for the full set (`rh-button`, `rh-alert`, `rh-dialog`, `rh-footer`, `rh-navigation-*`, …).

**Presentations:** do **not** require RHDS web components at runtime. Keep decks as self-contained HTML per the presentation skill; borrow visual rules (type, colour, icons) from RHDS/branding.

---

## 5. Agent workflow

1. Identify surface: **presentation** | **RHDS web** | **PatternFly app** | **AI feature**.
2. Open the matching skill (this one for RHDS web).
3. Read the relevant `docs/foundations/*` or `docs/patterns/*` file from the local clone before inventing CSS.
4. Prefer tokens and `<rh-*>` elements over custom markup.
5. For AI UX, also load `skills/rh-ai-guidelines`.
6. For icons, load `skills/red-hat-icons` (auto-pick + catalog).

---

## 6. Checklist

- [ ] Treated RHDS as golden for digital UI decisions
- [ ] Used tokens / foundations instead of hardcoded one-offs (except presentation brand hex shorthand)
- [ ] Used RHDS elements where building web UI
- [ ] Did not force web-component runtime into self-contained HTML decks
- [ ] Icons via `@rhds/icons` / red-hat-icons skill
- [ ] AI features follow rh-ai-guidelines
