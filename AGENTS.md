# AGENTS.md — VUB Learning Platform

## What this repo is

**VUB Learning** — the Veterans Upward Bound course platform for WV Veterans Upward
Bound. It is a **static site hosting five independent courses**, not a single course.

> **Repo naming:** this repo was renamed `VUB-Financial-Readiness` → **`vublessons`** on
> 2026-07-28, matching the `package.json` name. It carried the old name from when it held
> only the Financial Readiness course — which is now **one of five** courses here.
> GitHub redirects the old URL, so stale clones and links keep working, but use
> `doclegg05/vublessons`. Older `docs/` and `_archive/` references to the previous name
> are historical and were left as-is.

**Live site:** <https://vublessons.com> — Netlify project `vubcourse`, built from `main`.

---

## Courses

| id | Course | Shape | Catalog key | Entry |
|:---|:-------|:------|:------------|:------|
| `computer-skills` | Intermediate Computer Skills | 8 weeks | `ics` | `courses/computer-skills/index.html` |
| `financial-readiness` | VUB Financial Readiness | 5 modules | `fr` | `courses/financial-readiness/financial-readiness.html` |
| `digital-literacy-1` | Digital Literacy — Level 1 (IC3 GS6) | 5 weeks | `dl1` | `courses/digital-literacy-1/index.html` |
| `digital-literacy-2` | Digital Literacy — Level 2 (IC3 GS6 + web app extension) | 6 weeks | `dl2` | `courses/digital-literacy-2/index.html` |
| `money-management` | Money Management (built by `scripts/mm/build.py`) | 7 weeks | `mm` | `courses/money-management/index.html` |

`courses.json` at the repo root is the **catalog source of truth**. It drives the homepage
cards and each course console. Adding or renaming a lesson means editing `courses.json`
*and* the course tree — they are not generated from each other.

Digital Literacy L1 and L2 are the first two rungs of the Level 1 → 2 → 3 ladder.
DL2 authoring and validation: `docs/digital-literacy-2/HANDOFF.md`.
Design spec: `docs/specs/2026-06-24-digital-literacy-l1-design.md`.

---

## Layout

```
index.html          # platform homepage (catalog, data-driven from courses.json)
404.html
courses.json        # CATALOG — drives homepage + consoles
courses/            # the five course trees (see table above)
instructors/        # intake form, class rosters, assessment service kit, syllabus overview
shared/             # cross-course CSS/JS — loaded by every page via /shared/... absolute paths
assets/             # brand images, seal, flag, self-hosted fonts
docs/               # specs, plans, handoffs, migration manifest, meeting notes
scripts/            # build-site.js, gen-flag.py
tools/              # link-check.py, brand asset builder
tests/              # Playwright: content/ + functional/
video/              # DL1 lesson-video sources (MP4s are NOT committed)
_archive/           # provenance README only — payload is git-ignored
```

`shared/` is the platform layer: `brand.css`, `shell.css`, `shell.js`, `text-size.js`,
`progress.js`, `glossary.css`, `glossary.js`, `print.css`, `video-ids.js`. Course pages
reference these with **root-absolute** paths (`/shared/text-size.js`), so they only resolve
when served from the site root — not by opening the file directly off disk.

---

## Commands

```bash
npm run build:site      # copy the deployable tree into dist/site (what Netlify runs)
npm run dev             # serve the repo root
npm run serve:dist      # serve the built output
npx playwright test     # functional + content tests
python tools/link-check.py   # internal link integrity (expects 0 broken)
```

The build is a **copy, not a bundler** — the tree is already deployment-shaped.
`scripts/build-site.js` copies `PUBLISH` items, asserts a `REQUIRED_FILES` list survived,
and strips `.mp4`/`.mp3`/`.mov` as a safety net, except the six hash-verified compact DL2 videos listed in `courses/digital-literacy-2/media/manifest.json`.
If you add a load-bearing top-level file, add it to `PUBLISH`.

**Known failing tests:** the 5 `tests/functional/dl1-sidebar-scroll.spec.js` cases fail on
`main` (resource link not in viewport after scroll). Pre-existing — verify against a clean
checkout before blaming your change.

---

## Deployment

Netlify builds `main` with `npm run build:site` and publishes `dist/site`.
`netlify.toml` also defines the **pretty-URL redirects** (`/financial-readiness`,
`/computer-skills`, `/syllabus`, `/intake`, `/classes`) and the security/cache headers.

Both this repo and the retired `VUB-Course` repo also have **GitHub Pages** enabled.
Pages serves the repo root directly, so it ignores `netlify.toml` — the pretty URLs 404
there. `vublessons.com` is the real site; treat any `github.io` copy as incidental.

`dist/` is git-ignored. Never commit build output.

---

## Rules

- **DO NOT** embed copyrighted software screenshots without a fair-use justification.
- **DO NOT** add external CDN dependencies — a content test asserts the homepage has zero.
  Fonts are self-hosted in `assets/fonts/`.
- **DO NOT** use fonts smaller than 24pt for slide body text.
- **DO NOT** rely on colour alone to convey information.
- **DO NOT** change pricing, positioning, or learner-facing policy without being asked.
- **DO** keep assessments aligned with the lesson that teaches them (see below).
- **DO** ensure full keyboard navigation and visible focus indicators.
- **DO** run `link-check.py` after moving or renaming anything.

### Assessment alignment

Each course's pre-test and post-test must cover **the topics its lessons actually teach**,
and pre/post must stay **parallel** — same categories, same counts — or the gain
comparison in the results screen is meaningless.

This has broken once already: Computer Skills Week 2 was changed from Video Conferencing
to Windows Tips & Productivity during the M3 consolidation, but the six Zoom/telehealth
questions were left in the tests for months. When you change what a week teaches, update
in the same commit: the interactive test, the printable test, the printable **answer key**,
the topic list on the intro screen, and `syllabus-overview.html`.

**Computer Skills pre/post categories (20 questions):**

| Category | Questions |
|:---------|:----------|
| VA Online Services | 3 |
| Windows Tips & Productivity | 3 |
| Email (Gmail) | 3 |
| Microsoft Office (Word/Excel) | 5 |
| Cloud Computing | 3 |
| AI Tools | 3 |

---

## Audience & pedagogy

Veterans, mostly older adults, many retired; they have completed a Basic Computer Skills
course and work in a lab with individual workstations. Design for that reader.

Apply Knowles' andragogy: respect prior experience, keep it problem-centred and
task-based rather than theoretical, make relevance explicit (VA benefits, telehealth,
household budgets), and give immediate hands-on practice. Celebrate progress.

### Accessibility (WCAG 2.1 AA)

- 4.5:1 contrast for normal text, 3:1 for large text (24px+)
- Full keyboard navigation; visible focus indicators
- Screen-reader-compatible structure; no auto-advancing content
- Semantic controls — interactive elements are `<button>`, not styled `<div>`
- The sitewide text-size control (`shared/text-size.js`) must load on every learner page

---

## Design system

```css
/* Source of truth: shared/brand.css */
--navy:       #0A3161;   /* Old Glory Blue: chrome, headings, primary buttons */
--navy-deep:  #07223F;   /* app bar, footer, dark bands */
--navy-mid:   #123E72;
--navy-light: #2C5AA0;
--red:        #B31942;   /* Old Glory Red: calls to action */
--red-dark:   #8B1432;
--gold:       #C9A227;   /* rules and decoration; 2.3:1 on cream, never small text */
--gold-light: #E4C45A;   /* gold text on navy-deep */
--cream:      #FDF9F4;   /* page background */
--off-white:  #F5F7FA;
--ink:        #16243A;   /* body text */
--muted:      #46566D;   /* secondary text */
--success:#1E7F44; --danger:#C2283C; --warning:#B5840B (icons/large text only); --info:#1A6E86;
--focus:      #F5C84C;   /* inner band of the focus ring; pair with a navy outline */
```

Typography (`shared/brand.css`): headings in `'Playfair Display'`, body in `'Source Sans 3'`, both
self-hosted in `assets/fonts/`, with Georgia and Segoe UI fallbacks. Base 18px, slide body 24px,
line-height 1.7. Individual course pages may still use their own stacks.

---

## Conventions

- Directories and files: lowercase with hyphens (`week-01`, `pre-test.html`)
- Semantic HTML5; CSS custom properties for theming; 2-space indent
- Each weekly presentation: title slide with objectives → content slides → handout prompts
  → knowledge checks → summary → completion slide
- Navigation: arrow buttons, arrow/PageUp/PageDown/Home/End keys, chapter tabs, progress
  bar, slide counter, touch/swipe, and `localStorage` progress persistence

---

## History

This repo is the result of a three-milestone consolidation (June 2026) that folded three
drifting copies of the Computer Skills course, plus the Financial Readiness deploy repo,
into one canonical tree. Plans and acceptance contracts are in `docs/plans/`; the
provenance index is `_archive/README.md`.

The standalone `doclegg05/VUB-Course` repo is **retired** — its content lives here under
`courses/computer-skills/`. Do not restore it as a source of truth.

Docs under `docs/` describe the state at the time they were written and include stale
Windows paths (`C:/Users/Instructor/Dev/...`). Treat them as history, not instructions.

---

*VUB Learning — building technology confidence for veterans.*
