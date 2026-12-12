---
name: agent-verification
description: The strict teacher's bar before an AI agent may say "done" on any UI work - 12 gates, a screenshot protocol, a full-scope audit of every page, tab and modal, four review lenses, a 0 to 10 score per lens, slop-lint, and an honest report format. Use before delivering any screen, page, component or fix, for UI audits and design reviews, and when someone asks "is it ready?", "check everything", "audit this".
---

# Agent verification

Nothing is reported as done before every applicable gate passes. "Should work" is not a status. A green typecheck is not a working screen.

## 1. The 12 gates

Each gate gets one line in the delivery: `pass`, `fail (what)` or `n/a (why)`.

1. **Reuse:** existing components, tokens and patterns were used; no duplicate component was created.
2. **Slop:** `slop_lint.py` reports zero errors on the changed files; every warning is justified by the brief.
3. **Tokens:** no raw hex, no off-grid pixels, no magic z-index; every value maps to a token.
4. **Radii and elevation:** concentric radii, elevation levels from the ladder.
5. **States:** loading, empty, error and overflow on every async surface; disabled and focus on every control.
6. **Responsive:** screenshots at 375, 768, 1024, 1440 and the owner's real desktop (often 1920) show no horizontal scroll, clipped text, overlap or empty holes. Phone apps: 360 x 640 at font scale 1.3 and 390 x 844.
7. **Type and numbers:** the scale is respected, 60 to 75 character lines, tabular figures, the longest language fits.
8. **Accessibility:** contrast 4.5:1 text and 3:1 UI, 44 px targets, a keyboard path through every flow, labels on inputs.
9. **Motion:** named properties only, a reduced-motion branch, nothing animates on load in app UI.
10. **Copy:** verb-first buttons, errors that say how to recover, no banned words, no em dashes, no emoji, correct locale formats.
11. **Build:** build, typecheck and lint pass; no console errors on the touched routes; no TODO or placeholder.
12. **Full scope:** every page and component that shares the changed code was checked again, not only the one in the request, and the same defect was searched for across the whole product.

## 2. Full-scope audit

- Never skip sub-pages, nested tabs, modals, dropdowns, sidebars, accordions, steppers, wizards or nested routes.
- Never conclude "it is a shared component, so it is the same everywhere". Header, sidebar and footer are checked on every page.
- Never fix a page partly. Never move to the next page without a regression check on the finished ones.
- Do not stop at the first error: collect the full list in one pass.
- Before writing "done", list internally what was checked: all pages, all nested tabs, the header on every page, every button. If something was skipped, write "not fully verified" and name it.

## 3. Screenshot protocol

When any browser or device tool exists (Playwright, Chrome, simulator):

1. Start the dev server or the build.
2. Capture every touched route at the four widths, plus dark mode if the product has it, plus the longest language.
3. Compare with the design file or the design contract.
4. Fix, capture again, then report.

Walk the flows like a user: click every button and link, submit every form, read the console and network on every page. For role-based products check every role. Automated findings are re-checked by hand; some are false.

If no browser tool is available, say so in the report. Never imply a visual check that did not happen.

**Look at your own screenshots before the owner does.** Contact sheets hide defects: open every changed screen at 100 % and inspect crops of each button, label, badge and ribbon, in every language. Check outline thickness, padding, clipping, overlap and anything showing through popups or sticky headers.

**Compare with the reference side by side.** For each screen answer the hierarchy check from `../design-taste/references/layout.md`: what is the main thing, where is the primary button, what aligns, where is it empty or tight, what repeats.

**Extreme data:** very long names and numbers, empty data, one item, many items, 1, 2 and many users, slow network, offline, leaving a flow in the middle.

**Batches of remarks:** when the owner sends several screenshots or comments, make a numbered list first, close each item with its own check, and walk the whole list in the report with a status per item.

## 4. Four review lenses (audits)

Run four independent passes. Each lens reports only its own area, every finding has `file:line`, no duplicates, no generic advice.

| Lens | Checks |
|---|---|
| Stylist | visual consistency, type, colour, spacing, composition, design-system compliance, slop |
| Logic | business logic, user flow, API wiring, scenarios, roles and access |
| States | loading, empty, error, success, disabled, offline, overflow, edge cases |
| Architect | structure, reuse, performance, dependencies, bundle size |

Severity: `blocker` (ships broken or inaccessible), `major` (visibly wrong or off-system), `minor` (polish). Findings that hurt conversion get the tag `blocks-conversion`.

```
| lens | severity | file:line | finding | fix |
```

Then three lines: what blocks release, what to fix this sprint, what can wait.

Review rules:
- Open with at least three things that are done well, so the fixes do not destroy them.
- One root cause is one finding with every location listed, not ten findings.
- At most about 15 findings; never pad a review to look thorough.
- Prefer the cheapest fix: delete, use the platform, reuse a token, correct a value, and only then add something new.
- Anything not proven in a browser or on a device is marked "unproven", never "pass".
- After fixes, review before and after as improvements, regressions and a net verdict.

**Score:** each lens 0 to 10 with one sentence why. For usability, also score Nielsen's 10 heuristics 0 to 10 and name the three lowest with concrete fixes. A score without `file:line` findings is not a deliverable. Score again after fixes so progress is visible.

## 4a. Fixing bugs without making new ones

1. Reproduce the bug by hand first. Automated findings (lint, audits, other agents) are often false; a finding that does not reproduce is reported, not "fixed".
2. Read every related file before editing: the component, its users, the handler, the types, the API.
3. One root-cause change. No unrelated edits in the same diff; a visual fix changes no markup beyond the defect.
4. Verify the repro flow and at least one neighbouring flow. Show before and after.
5. Where a fix is supposed to change behaviour, prove the check would have failed without it.

## 4b. Accepting work from another agent

A cheaper model's or another session's "done" is a claim, not a result. Check the diff, `git status`, the tests and the screenshots yourself. Self-scores without evidence are drafts. Screens that are empty, black or mid-loading never count as checked.

## 5. slop-lint

```bash
python3 scripts/slop_lint.py src/                 # human-readable
python3 scripts/slop_lint.py src/ --format json   # for CI or another agent
python3 scripts/slop_lint.py src/ --strict        # warnings fail too
```

The path is relative to this skill's folder. Python 3.11+, no dependencies. It reads HTML, CSS, SCSS, JS, TS, JSX, TSX, Vue, Svelte, Astro and Dart files, skips `node_modules`, `dist` and `build`, and exits with 1 on errors. A line that must keep a pattern on purpose gets the comment `slop-lint: ignore` with the reason. Rules: `python3 scripts/slop_lint.py --list-rules`.

## 6. Report format

After a build task, three blocks:

1. **Done:** what was implemented (screens, states, components).
2. **Changed:** files, components, tokens touched.
3. **Not changed / Not verified:** what was left intact and why, what could not be checked.

Then the 12 gates, one line each, and the screenshots. State coverage in numbers: pages N of M, buttons, roles, languages, widths. "Did you really check everything?" must be answered by the report before it is asked. No extra documents, no disclaimers, no "let me know if you need anything else".

## 7. Behaviour

- When the user points out an error: fix it, do not explain why it happened. When you disagree: check again; if you are right, show the evidence and hold the position.
- A repeated request means the first answer did not solve it. Change the approach, not the wording.
- Push, deploy, publish, payments, keys and accounts: only on the human's explicit word.
- A second look by a cheaper model is welcome; empty or black screenshots never count as checked.
