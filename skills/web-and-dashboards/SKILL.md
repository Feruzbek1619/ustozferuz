---
name: web-and-dashboards
description: Build websites, web apps, SaaS and admin dashboards that hold up in real use - discovery before code, three-layer tokens, unhappy states first, tables and numbers done right, forms, i18n and locale formats, HTTP error handling, ordered code. Use for any landing page, web app, dashboard, admin panel, Figma-to-code or frontend fix.
---

# Web and dashboards

Load only what the step needs:

| Step | Read |
|---|---|
| Lists, forms, data, anything async | `references/states.md` |
| Colours, spacing, radius, z-index, elevation | `references/tokens.md` |
| Visual direction and slop | `../design-taste/SKILL.md` |
| Before saying done | `../agent-verification/SKILL.md` |

## 1. Discovery, in one batch, before any UI code

Read together: `package.json` (stack, UI, animation and icon libraries), the Tailwind config or `@theme` in CSS, token files, `components.json` and the list of `components/ui`, `DESIGN.md` and `CLAUDE.md`, and at least 2 existing screens that share components with the task.

Then find **everything related** to the change: the component, every page that imports it, modals, handlers, types, the API client, the store, and on the backend the endpoint, serializer and permissions. A header fix is checked on every page that has the header.

Ask only when the answer changes architecture or a wrong guess costs real rework. Otherwise decide, state the assumption in one line, and continue.

## 2. Build order

1. **Tokens first** (`references/tokens.md`). Light and dark together.
2. **Unhappy states first:** skeleton, empty, error with recovery, overflow. Then the happy path.
3. **Real content.** Never lorem ipsum. Missing copy is written in the product's language.
4. **Components:** reuse `components/ui`, compose, never fork. A variant is a `variant` or `size` prop, not a copied component.
5. **Motion** per `../design-taste/references/type-and-motion.md`.
6. **Responsive** at 375, 768, 1024 (or 1280) and 1440. No horizontal scroll, no clipped text.

Flow of the design system is one way only: `tokens -> primitives -> composites -> sections -> pages`.

## 3. Dashboards

- **One question per screen.** The top row answers it with 3 to 5 KPIs; everything else explains it.
- **The main number is the largest thing on the screen.** Delta and period next to it: "+12 % vs last week".
- **Numbers:** tabular figures, right-aligned in tables, the same decimals in a column, units as a muted separate token. Large values abbreviated consistently (1.2 M) with the exact value on hover.
- **Charts:** position and length before angle and colour. A line for time, bars for comparison, no pies above 4 slices, no 3D, no dual axes without a reason. Never animate numbers counting up.
- **Freshness:** "updated 5 min ago" and a refresh action on every data block. Stale data is visible, not silent.
- **Filters live in the URL**, so a view can be shared and survives reload. The current sort is visible and remembered.
- **Bulk actions** appear in a fixed bar only when rows are selected.
- Every widget fails alone: an error in one block shows a retry there while the rest of the page works.

## 4. Forms

- A visible label on every field. Placeholder only for format hints.
- Validate on blur, clear the error as soon as it is fixed, never on the first keystroke.
- The submit button stays clickable; on submit show errors and move focus to the first invalid field.
- Mark optional fields "optional" instead of starring required ones. Remove every field this step does not need.
- Masks and defaults for the locale: phone `+998 90 123 45 67`, dates `DD.MM.YYYY`, the local currency, today's date, the only option preselected.
- Drafts are kept for forms longer than 3 fields.
- Button text is a verb plus an object: "Save changes", "Create invoice". Never "Submit" or "OK".

## 5. Language and locale

- **No user-facing string inside a component.** Everything through i18n or content files.
- **Never decide UI behaviour by translated text** (`/delivered/.test(label)`), only by machine codes (`statusCode`).
- Cache keys include the locale. Slugs are translated per language.
- Money: integer currencies have no decimals and use thin grouping: `1 250 000 сум`, not `1,250,000.00 UZS`.
- Test the **longest language** on every button, tab and table header, at 100 % zoom.

## 6. Network and errors

- 401: refresh the session once, then retry once. 403: "No access" message. 400: inline field errors. 500: a clear server error message with retry.
- After a successful create, update or delete: refetch the list; do not rely only on a local mutation.
- Optimistic UI only where a rollback is shown clearly.
- Offline (PWA and mobile web): a banner, queued actions marked, cached data read-only.

## 7. Code order

- Imports grouped: framework, libraries, project, styles. One component per file, name equals file name.
- Classes sorted: layout, box, typography, colour, state.
- No `any`, no `console.log`, no commented-out code, no unused imports, no `TODO` left behind.
- Inline styles only for truly dynamic values (progress width, a colour from the API) and SVG attributes.
- No libraries "just in case". No second UI kit next to the project's own.
- No new backend endpoint invented during a frontend task: stop and report what is missing.

## 8. Accessibility minimum

Contrast 4.5:1 for text and 3:1 for UI parts, visible focus on every control, a full keyboard path through every flow, labels on every input, icons `aria-hidden` with a text alternative, touch targets at least 44 px, heading levels in order.

## Done

Every applicable gate of `../agent-verification/SKILL.md` passes, with screenshots of every changed route at all widths.
