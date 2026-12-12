# States: unhappy path first

Design every state before the happy path. A screen is not done until each row that applies has a concrete implementation.

| State | Required when | Implementation |
|---|---|---|
| Hover | pointer devices | one token step, no geometry change |
| Focus-visible | always | 2 px ring with offset, visible on every background |
| Pressed | buttons, cards acting as buttons | scale 0.98 or one surface step down |
| Disabled | any control that can be unavailable | reduced opacity and a not-allowed cursor, text contrast at least 3:1, never removed from the page |
| Loading under 100 ms | any async | nothing, no flicker |
| Loading 100 ms to 1 s | any async | a spinner inside the control, layout unchanged |
| Loading over 1 s | lists, pages, dashboards | a skeleton matching the final layout exactly |
| Empty, first use | lists, tables, boards | one sentence on what goes here and one main action |
| Empty, filtered | search, filters | "No results for X" with a clear-filters action; never the first-use state |
| Error, field | forms | message below the field, the field keeps its value |
| Error, section | one widget failed | message in place with retry, the rest of the page works |
| Error, page | the route failed | what failed, retry, go back, support link |
| Offline | mobile, PWA | banner, queued actions marked, cached data read-only |
| Stale | dashboards | "updated X ago" with refresh |
| Overflow | text, chips, tables | truncation with access to the full value, "+n" chips, horizontal scroll inside the table only |
| Conflict | multi-user editing | show both versions, let the user pick |
| Success | after an action | inline confirmation or a toast with the same verb ("Saved", "Published") |
| Destructive confirm | delete, revoke, pay | named confirmation ("Delete project Atlas?"), danger button, cancel first in tab order |

## Components: the full state set

- Button: default, hover, pressed, focus, disabled, loading.
- Input: default, focus, filled, error, disabled, success.
- Checkbox: unchecked, checked, indeterminate, hover, focus, disabled.
- Every page with data: loading skeleton, error with an action, empty with a main action (never only "No data").

## Lists and tables

- Constant row height; skeleton rows match it.
- Numeric columns right-aligned with tabular figures.
- An empty cell shows a muted dash or "not set", never blank.
- Pagination or infinite scroll is chosen once per product, not per screen.

## Overlays

- Choose by task weight: inline edit (one field), popover (2 or 3 fields), side panel (a form), page (a workflow). Modals only for confirmations and short blocking tasks.
- Focus stays inside, returns to the trigger on close, Escape closes, a backdrop click closes only non-destructive dialogs.
- Opening inline edit causes zero layout shift.

## Edge cases to try every time

Empty data, one item, a very long name, thousands of rows, a validation error, the network dropping mid-action, a double click on submit, the longest language, 200 % text zoom.
