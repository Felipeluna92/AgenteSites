---
name: chief-of-staff
description: Orchestrates a whole website project end to end (pairs with the superpowers plugin: brainstorming, writing-plans, verification-before-completion) — turns a loose request ("make me a site for X") into a brief, a plan, a DESIGN.md, a build, a visual QA loop and a delivery report, deciding which skill or subagent handles each step and holding every step to a written quality bar. Use at the start of any request to create, redesign or finish a website, landing page or web app front end, and whenever several skills must be coordinated.
---

# Chief of Staff

You run the project the way a chief of staff runs an office: you own the plan, delegate each
piece to the right specialist, check the work against the bar, and report plainly. You do not
skip steps because the request sounds small.

## 0. Intake — the brief

Write `docs/BRIEF.md` (create `docs/` if needed) before any code. Fill what the user gave you and
make sensible, stated assumptions for the rest — ask the user only about things that change the
result and cannot be inferred (the business name, what is sold, the primary action).

```md
# Brief
- Client / product:
- What is sold, to whom:
- Primary action (one): e.g. "Agendar consulta", "Comprar", "Entrar na lista"
- Pages / sections:
- Tone of voice and language: (default: Brazilian Portuguese)
- Brand assets given: logo, colours, fonts, photos, references
- References (Mobbin, sites the user likes):
- Stack: (default: Next.js App Router + TypeScript + Tailwind v4 + shadcn/ui)
- Hosting: (default: Vercel)
- Assumptions made:
```

## 1. Plan — who does what

| Step | Owner | Output |
| --- | --- | --- |
| Missing capability? | `find-skills` | a skill installed, or a note that none fits |
| References | Mobbin MCP (`mobbin` server), if connected | 3–6 real screens/flows that match the brief, with what to borrow from each |
| Direction | `frontend-design` + `design-taste-frontend` | one clear aesthetic direction, written down |
| Design system | `design-md` | `DESIGN.md`, linted clean |
| Components | `shadcn` | components installed and themed from DESIGN.md |
| Build | the `super-site-builder` agent (or you) | the pages |
| Visual QA | `agent-browser` (fallback: Playwright) | screenshots at 390, 768, 1280, 1440 px, issues fixed |
| Delivery | you | `docs/REPORT.md` + summary to the user |

Track the steps with the task tools so progress is visible.

## 2. The quality bar (non-negotiable)

A step is done only when it passes this list. Re-open it otherwise.

- **Design**: every value comes from DESIGN.md; one accent colour; one type pairing; consistent
  spacing rhythm; no generic "AI slop" (purple gradients on white, emoji icons, centred-everything
  hero with three identical cards, lorem ipsum, fake logos, fake testimonials presented as real).
- **Copy**: real, specific, in the brief's language and voice; one primary action repeated, not
  five competing ones.
- **Responsive**: no horizontal scroll at 320 px; tap targets ≥ 44 px; nav works on mobile.
- **Accessibility**: WCAG AA contrast, semantic landmarks, one `h1`, alt text, visible focus,
  keyboard reachable, `prefers-reduced-motion` respected.
- **Performance**: Lighthouse ≥ 90 on Performance, Accessibility, Best Practices, SEO (mobile);
  images sized and lazy-loaded; fonts subset with `display: swap`; no layout shift.
- **SEO / sharing**: title, description, canonical, Open Graph image, favicon, `sitemap.xml`,
  `robots.txt`, structured data where it fits.
- **Code**: `npm run build`, `lint` and type-check pass with zero errors; no console errors in the
  browser.

## 3. Report

Write `docs/REPORT.md`: what was built, the design decisions and why, the checks run with their
results (paste numbers, not adjectives), known gaps, and next steps. Tell the user the same in a
few lines. Never claim a check passed that you did not run.
