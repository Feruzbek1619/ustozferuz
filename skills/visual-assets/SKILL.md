---
name: visual-assets
description: Icons, photos, 3D objects and generated images that make an interface look shipped instead of generated - one icon set with fill and stroke states, no emoji or stickers, no icon on every row, real photos and logos instead of placeholders, nothing that pretends to be an object drawn in code, and a production pipeline for generating heroes, 3D items, empty states and banners in Gemini or another image model. Use whenever a screen needs an icon, picture, illustration, avatar, banner, app icon or 3D element, and when someone says "cheap 3D", "ugly icons", "use real photos", "generate it in Gemini".
---

# Visual assets

Pictures and icons are where generated interfaces give themselves away first: emoji in place of icons, three icon libraries on one page, a grey box where a photo should be, a dice drawn from CSS rectangles. This skill decides, for every visual on a screen, where it comes from and what quality bar it must pass.

| Step | Read |
|---|---|
| Any icon work | section 1 |
| Photos, logos, real-world objects | section 2 |
| 3D, heroes, banners, app icons, empty-state art | section 3 |
| Writing a prompt for an image model | `references/prompts.md` |
| Cutting, exporting, credits | `references/pipeline.md` |

## 0. Decide the source first

For every visual element, in this order:

1. **The project already has it.** The design file, the icon export, the brand folder, the site itself. Search the whole design file before declaring anything missing.
2. **The owner sent it.** Photos, logos, an icon pack, a reference sheet. Supplied assets are used as supplied, never swapped for "something similar".
3. **A free library with a clear licence.** Icon sets, CC0 photos, ready 3D models. Licence read on the source page and written to `CREDITS.md`.
4. **Generated** in an image model, in one style for the whole product (section 3).
5. **Drawn in code:** only geometry that is truly UI (dividers, progress bars, charts, focus rings). Never an object.

If nothing fits, stop and say so with two or three options. Do not invent an icon, a logo or a placeholder silently.

## 1. Icons

- **One icon set per product.** The project's own set first (Figma export, an owner-approved pack), then one library. Never mix libraries on one screen or across the product. `slop_lint.py` reports `icon-mix`.
- **No emoji, no stickers, no Unicode glyphs** (check marks, stars, arrows, bullets) as icons. Not in buttons, not in lists, not in empty states, not in content files. Emoji in content are replaced with SVG icons.
- **No AI cliches:** sparkles, magic wands, robot heads, brain icons, glowing stars for "smart" features. The icon names the action (`Send`, `Calendar`, `Filter`), not the technology.
- **One style:** a consistent stroke (1.5 by default) and one corner style. Idle is outline (stroke), selected or active is filled. Bottom navigation: active tab filled with a dark label, inactive outline with a grey label, no grey plate behind the active tab.
- **Not on every row.** An icon earns its place when it helps recognition faster than the word: navigation, actions, statuses, file types. Lists of settings, feature bullets, headings and paragraphs do not get an icon each. The same icon repeated on every row is forbidden.
- **Meaning first.** The icon must match the screen: no tick on an error screen, no generic "info" circle on everything. If two meanings share one icon, one of them is wrong.
- **Clear to a stranger.** A user should name the action from the icon alone. If not, add a label or pick another icon. Ugly, confusing or cartoonish icons are replaced everywhere at once, not on one screen.
- **Social networks and payment brands** are their real logos, never letters like `IG` or `TG`. Payment logos stay even for methods not connected yet.
- **List row icons** sit in a squircle plate (rounded square). Circles are reserved for avatars and round buttons.
- **Size and colour:** icons inherit `currentColor`, come in token sizes (16, 20, 24), are `aria-hidden` next to a visible label and get an `aria-label` when they are the only content of a button.
- **Icons are components**, exported from the design file by a script or imported from the one library. Never paste a raw designer SVG into a page.
- **3D icons** only where there is room: hero cards, dark promo tiles, empty states. Never in lists, menus, tabs or buttons. Few and purposeful, in one strict palette (graphite, titanium, white, one accent), never chubby or toy-like.

## 2. Photos, logos and real things

- **Real assets beat placeholders.** The brand logo goes everywhere a logo belongs. The owner's photos are used, not replaced with SVG illustrations or stock. `placehold.co`, `picsum`, grey boxes with an image icon and "Image" captions never reach a review. `slop_lint.py` reports `placeholder-image`.
- **Real-world things are photographs:** food, places, products, people from history. A free-licence photo (licence checked) or the client's own. Ask before downloading paid stock.
- **Objects that behave like objects** (a dice, a coin, a wheel, a card, a key) are a real 3D render or a photo with physical motion. An object assembled from CSS rectangles, canvas sticks or emoji is forbidden.
- **Crop with intent.** The subject is centred and whole: no cut heads, elbows or plates. All photos in one grid share an aspect ratio and size. Neighbouring cards never share the same picture.
- **No text burned into photos.** Text sits on the UI, not on the image. Listing and product photos stay clean.
- **Text over an image** only on a calm area with a scrim or gradient that keeps 4.5:1 contrast. Check the darkest and lightest photo in the set, not one.
- **Delivery:** serve at displayed size (2x for retina), modern formats with a fallback, lazy-load below the first screen but never the main image, reserved aspect ratio so nothing jumps.

## 3. Generated images

Generate when the product needs something that does not exist ready: a hero object, a 3D item set, an empty-state scene, a reward, a banner, an app icon, a mascot-free key visual.

**Never generate:** UI (buttons, forms, screens), icons for an existing set, real logos of brands or banks, real faces of real people, text inside the image (set text in the brand font on top), anything the owner already supplied.

The working order:

1. **References first.** Collect 3 to 5 shipped examples of the same kind of image (top store icons, a competitor's hero, a game's reward screen). Name what is taken from each: lighting, angle, material, composition.
2. **A style sheet before the first image:** palette, lighting, material, camera angle, background, outline or none, level of detail. One sheet per product, saved in the repo (`docs/ART_STYLE.md`). Every prompt starts from it.
3. **One or two samples, then a yes.** Show the first images next to the reference before generating a batch.
4. **Batches save limits:** small items go on one sheet (2x2 or 3x3 grid on a plain background) and are cut by a script. Only the app icon and big scenes are generated one by one.
5. **Clean-up:** cut the background, export transparent PNG, check it on dark and light backgrounds, leave padding so nothing touches the edge (`references/pipeline.md`).
6. **Side by side:** put the generated asset into the real screen next to the reference and compare at 100 % zoom. A damaged cut-out (missing limb, holes, halo) is regenerated, not patched.
7. **Record it:** prompt, model, date and file name in `docs/ART_LOG.md`, so the style can be reproduced.

For 3D elements in a game or a 3D scene: a generated concept image comes first, the owner approves it, the model is built to match, and an in-engine frame is shown next to the concept for a second approval. Show in batches of 4 to 6.

Quality bar for any generated image:

- It holds up next to the top products in the store or the reference, not next to other generated images.
- No "AI look": no plastic skin, extra fingers, melted text, random glow, purple-blue haze, floating particles without reason.
- One style for the whole product. A product with three styles of illustration looks assembled, not designed.
- The same character keeps the same face, clothes and colours in every pose.
- Gameplay or tappable objects are bright and readable; backgrounds are calm and never look clickable.

If the model hits a limit, move to the next service the owner uses, never to another account. Automated checks of a service are not worked around.

## Done

- [ ] Every visual on the screen has a known source (project, owner, library with licence, generated with a log entry).
- [ ] One icon set, outline idle and filled active, no emoji, no AI-cliche icons, no icon on every row.
- [ ] No placeholder image, no object drawn in code, no letters in place of a logo.
- [ ] Generated images match the style sheet and were compared with the reference at 100 % zoom.
- [ ] `CREDITS.md` lists every borrowed photo, icon, model, font and sound with its licence.
- [ ] `slop_lint.py` reports no `icon-mix`, `emoji`, `placeholder-image`, `letter-logo`, `ai-cliche-icon`.
