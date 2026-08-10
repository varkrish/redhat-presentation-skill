# Icon sets and usage

Source: RedHat-UX/red-hat-icons README + demo (`docs/index.html`) + RHDS Icon guidelines.

## Set purposes

### `standard` (default)
Pictograms for general technology concepts in **marketing, presentations, web content, infographics, and diagrams**. Typically decorative; add visual interest beside text. ViewBox is commonly `0 0 36 36`.

### `ui`
Utilitarian icons for digital product UI — navigation and visual context. Must stay clear at small sizes. ViewBox commonly `0 0 32 32`. Many icons ship in outline + `-fill` variants.

### `microns`
UI icons for **very small** sizes. Prefer this over scaling down regular `ui` icons when space is tight. ViewBox commonly `0 0 20 20`.

### `social`
Social platform marks; often used as links. ViewBox commonly `0 0 30 30`. Prefer the non-`-square` variant unless a square badge is required.

## Markup from the official demo

The Netlify / Eleventy demo copies:

```html
<rh-icon set="{set}" icon="{icon}"></rh-icon>
```

Dependencies and behaviour: https://ux.redhat.com/elements/icon/

## File layout in the repo

```text
src/
  microns/*.svg
  social/*.svg
  standard/*.svg
  ui/*.svg
```

Naming: kebab-case, `.svg` extension. Build emits optimized SVG + ESM modules under package root (`standard/`, `ui/`, …) with license comment:

```html
<!-- © Red Hat, Inc. CC-BY-4.0 licensed -->
```

## Contributing (upstream)

- New icons require approval from brand-design@redhat.com
- Optimize with `npm run optimize` (SVGO)
- Conventional commits + changesets for PRs

Agents **must not** invent new brand icons. Request via brand design if a concept is missing.

## Full name list

See `icon-catalog.txt` (generated from `src/**/*.svg` in the cloned repo).
