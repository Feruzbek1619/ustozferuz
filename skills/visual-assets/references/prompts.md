# Prompts for image models

Templates for Gemini, Flow, or whichever image model the project uses. Fill the brackets from `docs/ART_STYLE.md`. Keep the style block identical across a product: that is what makes the set look like one designer made it.

## The style block (written once per product)

```
Style: [material, e.g. soft matte clay / glossy ceramic / brushed titanium / clean product photo].
Lighting: [e.g. soft studio key light from top left, gentle fill, soft contact shadow].
Camera: [e.g. three-quarter view from slightly above, 50 mm, no distortion].
Palette: [3 to 5 named colours from the brand, e.g. graphite #2B2F36, warm white #F4F2EE, accent #1F6F5C].
Background: [plain #FFFFFF / plain #00FF00 for cutting / soft gradient from #F4F2EE to #E9E6E0].
Detail: [high detail, crisp edges, no noise, no film grain].
Never: text, letters, numbers, logos, watermark, frame, extra objects, people unless asked, glow, sparkles, purple-blue haze.
```

## Single hero object

```
A single [object], centred, whole and fully inside the frame with generous empty margin on every side.
[What makes it ours: e.g. engraved geometric pattern on the rim, brand accent on one face].
[style block]
Square 2048 x 2048.
```

## Item set on one sheet (saves limits)

```
A sheet of [4 / 9] separate objects arranged in a [2 x 2 / 3 x 3] grid with wide equal gaps, nothing touching:
1. [object], 2. [object], 3. [object], ...
Each object centred in its cell, same scale, same camera angle, same lighting.
[style block]
Square 2048 x 2048.
```

Cut by script, then check every cell at 100 %.

## Empty state or onboarding scene

```
A calm illustration for an empty [inbox / cart / history] screen: [one object or small scene that explains the state, e.g. an open box with a folded receipt].
Simple composition, one focal object, lots of empty space at the top and bottom for UI text.
[style block]
Aspect 4:3, 1600 x 1200.
```

## App icon

```
App icon for [product: what it does in five words]. One bold object: [object] on a [colour] background.
Glossy, dimensional, readable at 48 px, strong silhouette, soft inner light, no text, no letters, no border, no rounded-square frame (the store adds it).
Compare level: top 10 apps in [category] on the App Store.
Square 1024 x 1024.
```

## Banner or poster key art

```
Full-bleed key art for [campaign]. Hero: [object or real situation] in the middle third, calm empty space at the top for a headline and at the bottom for a button.
No text in the image. [style block]
Aspect [9:16 / 1:1 / 16:9], [size].
```

The headline, logo and button are set afterwards in the brand fonts, with the same margins across the whole series. Never ask the model to write the text, and never place giant words behind a person.

## Character in several poses

```
The same character in [N] poses on one sheet: [pose 1], [pose 2], ...
Identical face, hair, clothes and colours in every pose. Whole body visible, nothing cut off.
[style block]
```

## Fixing a result

Change one thing per round and say what stays: "Keep everything the same, only make the shadow softer and move it to the lower right." Regenerating the whole prompt changes the whole image.

## Rules that save time

- Ask for a plain chroma background (#00FF00) when the asset will be cut out; ask for the real background when it will not.
- Name exact colours as hex values; "brand green" means nothing to the model.
- Name the letters exactly when text must appear on an object (a coin, a sign), or better, add it afterwards.
- Generate at least 2x the size the screen shows.
- Prompts and settings go to `docs/ART_LOG.md` with the file name, so the style can be repeated next month.
