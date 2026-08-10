# Local clones (golden sources)

Clone these repos somewhere on your machine for offline agent use. Prefer a **sibling directory** next to this skill repo (relative paths below assume that layout).

| Repo | Suggested relative path | Role |
|------|-------------------------|------|
| [red-hat-design-system](https://github.com/RedHat-UX/red-hat-design-system) | `../red-hat-design-system` | **Golden** digital DS — foundations, elements, patterns, AI guidelines submodule |
| [red-hat-icons](https://github.com/RedHat-UX/red-hat-icons) | `../red-hat-icons` | Icon SVG source (`@rhds/icons`) |

```bash
# From the parent of this skill repo (adjust as needed)
git clone --recurse-submodules https://github.com/RedHat-UX/red-hat-design-system.git
git clone --depth 1 https://github.com/RedHat-UX/red-hat-icons.git
```

If clones live elsewhere, point agents at that path or use GitHub raw / npm (`@rhds/icons`, `@rhds/elements`) instead.

Docs site: https://ux.redhat.com
