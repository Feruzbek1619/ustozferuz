# Craft details

The small things that separate a built product from an assembled one. Many of these ideas were learned from other design skills the studio used in real work (credited in `ACKNOWLEDGMENTS.md`); they are restated here in our own words and adjusted where the studio's rules differ.

## Direction

- **Write five lines before touching anything:** the product, its character (without the words clean, modern or premium), the world it lives in, one or two rich moments, and one signature detail.
- **Quiet frame, rich content.** Spend colour and craft on one or two things people will remember (a rendered object, a beautiful chart, a real photo). Keep navigation, toolbars and settings neutral. In the expressive register the rich moments are more frequent, but the frame is still quiet.
- **Surface mode:** a page that persuades (landing), one that operates (app UI), one that is read (docs) and one that is experienced (portfolio, game) need different ambition. Bold where it persuades or delights, precise where people work.
- **Refine or redesign, never half.** A refinement keeps the identity, copy and behaviour. A redesign replaces the whole visual world. A mix of both looks broken.
- **Light or dark from the real scene of use** (who, where, what light), not from the category.

## References (in addition to `references.md`)

- **Reference lock**, written before building: one dominant source, 3 to 5 traits that must survive, 1 or 2 borrowed details, how media will be handled, and what is rejected.
- **Never average references.** When they disagree, one wins and keeps its sharp traits. A dark reference, an acid one and a serif one blended together become the beige default.
- **A token keeps its role.** A colour taken as the call-to-action colour stays call-to-action only.

## Surfaces and depth

- **Elevation is declared once:** either a border or a shadow, not a 1 px border under a wide soft shadow.
- Hairline borders are the text colour at 6 to 10 % opacity. Resting shadows under 8 % opacity.
- Dark themes get depth from surface steps and a faint top highlight, not from glow.
- **Every list, table or board is a visible surface:** a border, or a background step with hairline row dividers. A bare text table on the page background fails, even in a minimal style. A slop clean-up must not remove the frame.
- On coloured surfaces, secondary text is a tint of that colour, not grey.
- Radii: controls 8 to 10, cards 12 to 16, panels 14 to 20; inner radius = outer radius minus padding, never below 4. Pills only on small controls.

## Colour budget

About 60 % canvas, 30 % structural surfaces, 10 % accent, judged on a screenshot, not from the token list. No pure #000 for text or backgrounds; one family of greys with no warm and cool drift.

## Type details (in addition to `type-and-motion.md`)

- At most 3 weights in the product. Hierarchy from size and space first, weight second.
- Table cells, list rows and form values are 14 or 16. 12 is for meta only (timestamps, legal, shortcuts). A whole table at 12 is a defect even though 12 is the floor.
- Line height falls as size grows: display 1.0 to 1.1, headings 1.15 to 1.3, body 1.5 to 1.6. Three lines or more of text need at least 1.4.
- More space above a heading than below it.
- Tracking in em, never tighter than -0.04em; no negative tracking on small text.
- Sentence case everywhere. No wide-tracked uppercase labels, no italic emphasis on one word.
- Inputs at least 16 px on phones, or iOS zooms the page.
- Proximity beats size: a label close to its value binds more strongly than any size difference.

## The parts nobody draws

Text selection colour, caret colour, scrollbars, the focus ring, link underline offset, tabular numbers, the favicon, the social preview image, the 404 page, the preloader. A product where these are themed reads as built, not generated. Inner pages, the footer and the 404 get the same care as the hero.

## Motion details (in addition to `type-and-motion.md`)

- **Frequency decides.** Actions done hundreds of times a day (shortcuts, command palette, typing) get no animation. Frequent actions get less. Rare moments may delight.
- Every animation has a named purpose: where something came from, a change of state, feedback, or an explanation.
- Duration tokens: 100, 150, 200, 300 ms. Modals, drawers and toasts up to about 400 ms. Close is faster and quieter than open; overshoot never on a close.
- Press feedback: scale 0.96 to 0.98 on press. Never animate from scale 0; start at 0.9 or more with opacity.
- Popovers grow from their trigger; modals stay centred.
- Once one tooltip is open, neighbouring tooltips open instantly.
- Stagger 30 to 40 ms per item, under 300 ms in total, and only once per page.
- Movement over about 40 px outside panels feels slow; 8 px is a good base distance.
- A short blur (about 2 px) during a crossfade hides the double image.
- Escape and focus are never blocked by a running animation. Meaning is never carried by motion alone.

## Interaction details

- **Task length decides the container:** under 10 seconds inline or in a slide-over; longer or multi-step gets its own page with a URL. Never stack modals.
- **One-field edits happen in place** without moving anything around them.
- **Destructive actions** name the exact object ("Delete workspace Analytics?"), use a destructive verb on the button and focus Cancel. Prefer undo where possible; people click through "Are you sure?".
- **Loading by time:** nothing under 100 ms, an inline spinner on the pressed control up to 1 s, a skeleton shaped like the result beyond that. Delay loaders by about 100 ms so they never flash.
- **Filtered-empty** states offer one click to clear all filters. Empty states stay inside the page's frame.
- **Icon buttons** have a real tooltip with the verb and the shortcut.
- **Inputs:** no decorative icons inside (search, clear and password toggle are fine), correct `type`, `autocomplete` and `inputmode`, paste never blocked, values kept after a server error, a warning before leaving unsaved changes.
- **Truncated text** has a way to see the full value. Flex children get `min-width: 0` so truncation works.
- **Links are links:** open-in-new-tab works; state that matters (filters, tabs, pages, open panels) lives in the URL.
- **One term per concept** across the product ("Projects" everywhere, never mixed with "Workspaces").

## Copy details (in addition to `copy.md`)

- No exclamation marks, no greeting headlines ("Welcome back!"), no filler like "Search anything...".
- A change always says what it is compared with ("+12 % vs last month").
- Mock data looks real (real-looking names, plausible amounts), never `[X]` or `123,456`.
- Cut half the words, then half again.

## Stress inputs

Every screen is tried with very long and very short text, 1 and 1,000+ items, slow network, offline, 401, 403, 429 and 500, the longest translation (often 30 to 40 % longer than English), 200 % browser zoom and 320 px width.

## Three quick hierarchy tests

1. **Squint:** blur the screenshot. The main thing must still be the first shape you see.
2. **Three seconds:** show the screen for three seconds. Can a stranger say what it is and what to do?
3. **Greyscale:** remove colour. Hierarchy and status must survive without it.
