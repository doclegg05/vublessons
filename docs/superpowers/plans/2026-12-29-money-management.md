# Money Management Implementation Plan

> **For agentic workers:** use superpowers:executing-plans. Britt approved building the whole course without another review stop (December 29, 2026).

**Goal:** Build the seven-week Money Management course, ready for Britt to review locally.

**Architecture:** Python generators in `scripts/mm/` write static pages into `courses/money-management/`. The lesson engine is a renamed copy of the guided Level 2 engine, so Level 2 output doesn't change. Two hand-written practice form pages share one small script with no storage or network calls.

**Tech stack:** Python 3.9 standard library, plain HTML/CSS/JS, Playwright.

**Spec:** `docs/superpowers/specs/2026-12-29-money-management-design.md`

## Global constraints

- Everything in spec sections 2, 3, 7 and 8 applies to every task.
- Names: course id `money-management`, progress key `mm`, globals `MM*`, storage `mmos:*`, forms `mm-pretest` and `mm-posttest`, record IDs `MM-PRE-…` and `MM-POST-…`.
- One or two actions per step slide, each with "You should see". No timers, breaks, capstone or scrolling slides. Slide text is at least 24px at 1366x768.
- No commit, push or deployment without Britt.

## Review focus

1. A practice form typed into, then refreshed: everything must be gone and nothing sent.
2. A practice form printed from any section: the "not valid" warning must be on every page.
3. A learner who joins mid-course: each week's starter file must work alone.
4. A test submitted offline: it must queue under `mmos:outbox`, never the Level 2 queue.
5. Text enlarged with A+: slide content must stay inside the panel at the default size and remain reachable when enlarged.

## Tasks

1. **Engine.** Create `courses/money-management/os/*`, `scripts/mm/{ui,guided,kit,build}.py`. Test: `tests/content/mm-course.spec.js` checks names and that no Level 2 name leaks.
2. **Ruth's numbers and Office files.** `scripts/mm/ruth.py` holds every figure once; `scripts/mm/office.py` writes the `.xlsx` and `.docx` starters and finished examples. Test: totals 2,260 in, 1,790 out, 470 left.
3. **Weeks 1 to 3.** `scripts/mm/week1.py` to `week3.py`.
4. **Practice forms.** `practice/medical-form.html`, `practice/financial-form.html`, `practice/practice-form.{css,js}`. Test: no storage, no requests, warning on every printed page, signature areas not fillable.
5. **Weeks 4 to 6 and test day.** `week4.py` to `week6.py`, `weeks/week-07/index.html`.
6. **Tests.** `os/items.js`, six assessment pages. Test: 20 and 20, matching topics and counts, balanced answers.
7. **Materials.** Course home, syllabus, instructor guide, handouts, home sheets.
8. **Site wiring.** `courses.json`, `netlify.toml`, instructor index, results email validation for `MM-` records, `AGENTS.md`.
9. **Verification.** Build, links, catalog, full Playwright suite, accessibility, slide fit at two sizes, visual check, Level 2 diff empty, independent review.

## Update, 2026-12-30: slide design

Britt rejected the first deck look (dark, neon, "Mission Control") and approved **Homeplace** from three working samples. This replaces any earlier deck styling in this document. Lesson content did not change.

- One stylesheet, `os/homeplace.css`, and one script, `os/deck.js`. The older deck and missions files are gone.
- Each press shows one action. Pictures enlarge (Z). All slides opens a map of the lesson (O). Menu holds jump, notes, full screen, text size and course home.
- The landscape moves with progress through the lesson. It holds still when the computer asks for reduced motion.
- Digital Literacy 2 is unchanged.
