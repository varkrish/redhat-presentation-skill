# Red Hat Standard — assets extracted from PPTX

Source deck: `The Taco Initiative_ A Modest Proposal for Workplace Wellness.pptx`  
Slide size: **13.333" × 7.5"** (12192000 × 6858000 EMU)  
Theme: `dk1=#151515`, `accent1=#EE0000`, `dk2=#5F0000`

Layout geometry and usage: [`references/rh-standard-layouts.yaml`](../../references/rh-standard-layouts.yaml)

## Folders

| Folder | Contents |
|--------|----------|
| `logos/` | Logo A PNGs used as layout chrome (title + content) |
| `icons/` | Content/social/pillar icons from the template + Taco deck |
| `photos/` | Large photo/background assets referenced by title layouts |

## Prefer for HTML

- **Logos in HTML decks:** keep using inline SVG from `assets/logos/RedHat-logo-inline.svg` (official, scalable). Use these PNGs only when matching PPTX pixel chrome exactly.
- **Icons:** prefer `@rhds/icons` / `skills/red-hat-icons` when regenerating; PNGs here are the PPTX originals for fidelity checks.
