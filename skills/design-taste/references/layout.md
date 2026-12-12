# Layout numbers

The defaults. A project's own tokens override every number here.

## Spacing scale (4 px grid)

| Token | px | Use |
|---|---|---|
| 1 | 4 | label to value, icon to its text in a chip |
| 2 | 8 | title to subtitle, inside small controls |
| 3 | 12 | between list rows, between buttons in a group |
| 4 | 16 | inside a block, between tiles, mobile edge on small phones |
| 5 | 20 | inside cards |
| 6 | 24 | screen edge, header to first block, between groups |
| 8 | 32 | between sections |
| 12 | 48 | between page sections on desktop |
| 16 | 64 | hero padding on desktop |

Off-grid values (5, 7, 10, 15, 18, 25) are bugs. `slop_lint.py` reports arbitrary Tailwind values off the grid.

## Grouping

- Gap inside a group is always smaller than the gap between groups. The eye reads distance as meaning.
- Title + subtitle: 8. Label + amount: 4. Amount and its currency sit on one baseline.
- Groups: 24 to 32 apart. Never one equal step for a whole column of text.
- A row of neighbours shares one height. Left edges align across the whole screen.

## Containers

| | Width |
|---|---|
| Reading text | 60 to 75 characters per line |
| Marketing page | 1200 to 1280 content, 24 to 64 side padding |
| Dashboard | fluid, sidebar 240 to 280, content max 1600 |
| Forms | 480 to 640 single column |
| Modals | sized by content; small 400, medium 560, large 800 |
| Sheets (mobile) | full width, height by content, always reaching the bottom edge |

Fixed pixel widths on containers break the smaller screens; use max-width.

## Hierarchy check (answer for every screen)

1. What is the main thing? Is it the biggest and first?
2. Is the primary button at the bottom and in the same place as on other screens?
3. What is aligned with what? Do left edges line up?
4. Where is it empty, where is it tight?
5. Does any shape, text or picture repeat?
6. Is anything touching an edge, clipped or overlapping, in every language?

## Tiles and mosaics (expressive register)

- Not four equal tiles in a row: mix one tall, two short, one wide, a strip.
- The picture takes 60 to 70 % of the tile width.
- A tile with more than a third of empty middle is made smaller.
- A tile without a visual (colour, object, shape) is not finished.

## Cards (calm register)

- Radius from the token list (often 12 to 20 for cards, 8 to 12 for controls).
- 1 px border, no resting shadow; hover may add a soft tinted shadow.
- Action buttons in table rows and cards are always visible, never only on hover.
- Toolbars (search, tabs, filters, view toggle) sit in one fixed-height bar.
- KPI cards carry context (change, mini chart or progress), not only a number.

## Z-index scale

`base 0, raised 10, sticky 20, dropdown 30, overlay 40, modal 50, toast 60`. Sticky headers are opaque. Nothing sits above the modal layer except toasts.
