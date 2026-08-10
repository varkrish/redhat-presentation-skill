---
name: rh-ai-guidelines
description: >-
  Red Hat AI design language — transparency notices, AI iconography (sparkles),
  color rules for AI features, chatbot avatars, animation, and legal
  requirements. Sourced from RHDS docs/ai-guidelines (project-felt/ai-guidelines).
  Use when designing or reviewing AI-enabled UI, chatbots, generative features,
  or AI disclosure patterns.
tags:
  - redhat
  - ai
  - rhds
  - chatbot
  - transparency
---

# Red Hat AI Design Guidelines

> Golden AI UX rules from the RHDS submodule:  
> https://github.com/RedHat-UX/red-hat-design-system (`docs/ai-guidelines`)  
> Upstream content: https://github.com/project-felt/ai-guidelines  
> Published with RHDS at https://ux.redhat.com

**Read the files in `references/` before designing or reviewing any AI-enabled experience.**

---

## 1. Core principles (always)

From `references/ai-design-principles.md`:

1. **Be transparent** — labels and visual cues that the user is interacting with AI.
2. **Personable, not human** — polite Red Hat voice; never pretend to be a person.
3. **Stay on brand** — brand.redhat.com + PatternFly + RHDS (ux.redhat.com).

---

## 2. Topic index

| Topic | File |
|-------|------|
| Principles | `references/ai-design-principles.md` |
| Legal | `references/legal-requirements.md` |
| Transparency notices | `references/transparency-notices.md` |
| AI iconography / sparkles | `references/iconography.md` |
| Color (no AI-only gradients) | `references/color.md` |
| Chatbot avatars / launch | `references/chatbot-avatars.md` |
| Animation | `references/animation.md` |

---

## 3. Hard rules agents must not violate

- **Don't** use colour or gradients to mark something as AI — same palette as the rest of the UI (`color.md`).
- **Don't** invent new sparkle/AI icons — use approved UI icons (`iconography.md`); pair with red-hat-icons / `@rhds/icons` (`ai-*` UI set).
- **Don't** use robot/brain metaphors for humans or as generic decoration.
- **Do** disclose AI-generated content and AI-related features per `transparency-notices.md`.
- **Do** use chatbot avatar rules from `chatbot-avatars.md` (no random robot swaps).

Icon SVGs: resolve names via `skills/red-hat-icons` (e.g. `ui/ai-edit`, `ui/ai-chat`, `standard/ai-ml`).

---

## 4. Authority

1. These guidelines (RHDS AI submodule) for AI-specific UX  
2. RHDS golden skill for general digital foundations  
3. Local `branding.mdc` for condensed colour/type shorthand  

If unsure, open the matching `references/*.md` file — do not improvise.
