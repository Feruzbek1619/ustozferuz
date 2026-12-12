# Phone apps

Rules that apply on top of the rest of `design-taste` when the product is a phone app.

## Reach and size

- Primary actions in the thumb zone: the main button at the bottom, paging and controls low.
- Touch targets at least 44 x 44 pt (48 dp), 12 apart. Everything readable inside the safe area.
- Text never under 12; body 16; large font scale 1.3 must still fit.
- Check at 360 x 640 (small Android) and 390 x 844 (common iPhone) at minimum.

## Navigation

- Bottom navigation: 3 to 5 items. Active tab filled icon with a dark label, inactive outline icon with a grey label, no grey plate.
- Every screen has a back or close. A sheet has the title left and the close button right on one line.
- A screen header: back on the left, title centred, one row.
- Pause (in games) holds only Continue, Restart, Menu. Settings live behind a gear, not inside the pause.

## Surfaces

- Sheets are the default overlay; dialogs only for confirmations. A sheet's height follows its content and reaches the bottom edge.
- An overlay repeats its parent's background exactly; no colour jump.
- List row icons sit in squircles. Circles are for avatars and round buttons only.
- Chevrons in rows are grey; the selected check in a list is the text colour; a destructive row is red.
- Skeletons are grey blocks in place of text, icons hidden, backgrounds kept.

## Behaviour

- The app is usable in 10 seconds: no sign-in, form or long tutorial before value. Teach by doing, not by text.
- Every touch gives feedback within 100 ms (motion, and haptics where it fits); a reduce-motion setting turns motion down.
- Progress saves after every step; a "Continue" waits on the home screen; a closed app never loses state.
- Undo for the last action, confirmation for anything irreversible, exit from a game asks first.
- Offline: a banner plus cached content, and a retry button.
- Long choices (language, country) are one row opening a searchable sheet.
- Settings include language in one row, sound, vibration, reduce motion, restore purchases, delete data, licences.

## Store and growth surfaces

- Reasons to return are designed, not hoped for: something for today, tomorrow, this week.
- A shareable result picture (1080 x 1920) with the brand on it.
- Ads never at launch, mid-action, on an error or before a result; never in the first minutes.
