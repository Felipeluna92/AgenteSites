---
name: design-md
description: Write, read, lint and apply a DESIGN.md — the open format (google-labs-code/design.md) that describes a visual identity to coding agents with YAML design tokens plus markdown rationale. Use before building any site or UI with no DESIGN.md yet, when the user gives a brand (logo, colours, references, a Mobbin screen) to capture, when a DESIGN.md exists and its tokens must drive the code (Tailwind, shadcn theme, CSS variables), or when a design changes and the file must be updated and diffed.
---

# DESIGN.md

A `DESIGN.md` at the project root is the single source of truth for the look of a site. Tokens
(YAML front matter) give exact values; prose explains *why* they exist and how to apply them.
Every page, component and theme file is generated **from** it, never the other way around.

Full specification: `references/spec.md`. A complete real example: `references/example-heritage.md`.

## When there is no DESIGN.md

1. Gather the brief: what is sold, to whom, tone, the one primary action, any existing brand
   assets (logo, colours, fonts, screenshots, Mobbin references).
2. Pick a direction with intent (see the `frontend-design` and `design-taste-frontend` skills):
   one palette with a single accent, one type pairing, one radius scale, one spacing scale.
3. Write `DESIGN.md` with, in this order:
   - Front matter: `name`, `colors`, `typography`, `rounded`, `spacing`, optionally `components`
     (each component maps properties to token references like `{colors.primary}`).
   - `## Overview` — the mood in two or three sentences.
   - `## Colors` — each token, its hex, its job.
   - `## Typography` — the scale and where each level is used.
   - `## Layout` — grid, max width, section rhythm, breakpoints.
   - `## Elevation & Depth`, `## Shapes`, `## Components`, `## Motion` as needed.
   - `## Do's and Don'ts` — the rules a reviewer will hold the build to.
4. Lint it and fix every error before writing any UI code:

```bash
npx -y @google/design.md lint DESIGN.md            # or: npx -y -p @google/design.md designmd lint DESIGN.md
```

Contrast findings below WCAG AA (4.5:1 body text, 3:1 large text and UI) are errors for this
project, even when the linter reports them as warnings.

## Applying a DESIGN.md

- Map tokens 1:1 into the stack: CSS custom properties on `:root` (and a dark variant when the file
  defines one), the Tailwind theme (`@theme` in Tailwind v4), and the shadcn theme variables
  (`--background`, `--foreground`, `--primary`, `--radius`, …). The `shadcn` skill covers applying
  a DESIGN.md to shadcn/ui.
- Never hard-code a colour, font size, radius or spacing value that is not in the file. If a new
  value is needed, add it to DESIGN.md first, lint, then use it.
- Load only the fonts the file names.

## Changing the design

Edit DESIGN.md, lint, then diff against the previous version to see token and prose regressions:

```bash
npx -y @google/design.md diff DESIGN.md DESIGN.prev.md
```

Then propagate the change through the theme files and re-check the pages visually
(`agent-browser`).
