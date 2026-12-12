# Asset pipeline

From a generated or downloaded file to an asset that ships.

## Cutting the background

1. Generate on a plain background (white or chroma green).
2. Remove it with a flood fill from all four edges plus inner holes (the space inside a handle or between fingers), or with a background-removal tool.
3. Check the result on a dark background (#111) and a light one (#FFF): halos, fringes and leftover pixels show up on one of them.
4. A damaged cut-out (missing part of an elbow, a hole in a plate) is regenerated, not patched with a brush.
5. Never fake transparency with a MULTIPLY blend in a design tool; the asset breaks on any other background.

## Cutting a sheet

- Detect the objects by the background colour, not by a fixed grid; models do not keep exact cells.
- Keep equal padding around each object (8 to 12 % of its size) so nothing touches the edge of its box.
- Name files by meaning (`reward-coin.png`), not by index.
- Look at every cut file at 100 % before it goes into the app.

## Export

| Use | Format | Size |
|---|---|---|
| UI icons | SVG component | token sizes 16, 20, 24 |
| Objects with transparency | PNG or WebP with alpha | 2x and 3x of displayed size |
| Photos | AVIF or WebP with JPEG fallback | displayed size x 2, under 300 KB |
| App icon | PNG, no transparency | 1024 x 1024 master |
| Social and store images | PNG or JPEG | the store's exact sizes |

## Credits

`CREDITS.md` in the repo, and a Licences screen in apps, list every borrowed asset:

```
| asset | source | author | licence | link |
```

Prefer CC0 and licences that need no attribution in the app; read the licence on the source page itself, not on an aggregator. Generated assets get a line in `docs/ART_LOG.md` (prompt, model, date) instead.

## Before it ships

- [ ] Asset in the real screen, compared with the reference at 100 %.
- [ ] Same scale, lighting and angle as the other assets of the set.
- [ ] Nothing cut off, nothing touching the edge, no halo on dark and light.
- [ ] File size within budget, correct format, 2x available.
- [ ] Credit or art-log entry written.
