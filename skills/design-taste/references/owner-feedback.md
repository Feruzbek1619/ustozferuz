# Real corrections and the rules they became

Every rule below came from a correction the studio owner gave on a real screen, or from a bug found before release. If a rule is broken, the same correction will come again. Quotes are translated from Russian.

| What the owner said | The rule |
|---|---|
| "Boring, I don't want to play / use it" | Every screen has a hero, motion and one light touch of personality. A bare list, an empty white card, text instead of a picture: redo. |
| "There are ready solutions. Why do it yourself, it often turns out awful" | References first (shipped products), then ready code, then your own. |
| "No stickers, no AI-looking icons" | One icon set in one style. Large objects are a real photo or a 3D render. One style per screen. |
| "Icons are cut off", "it sits right against the edge" | Edge 24, between blocks 32. Nothing touches the edge or a neighbour. A layout test checks it. |
| "The shadow sits badly" | One soft shadow style for everything, under the object. An object in the air: shadow further and lighter. |
| "Not in one long row" | Long choices are one row that opens a sheet with search. At most 6 options in a row. |
| "Don't fill it in automatically. Ask" | No invented names or data. Ask in one dialog at the moment the data is needed. |
| "I tossed the coin, it shows it, and so what?" | Before an action the user sees what is decided; after it, what happened and what to do next. A "?" in the corner explains each mode with a picture and 2 lines. |
| "Look at the spacing, the fonts, the sizes; boring and illogical" | The main thing is large and first, the button at the bottom, an even 24 edge, a small fixed set of type sizes, tiles of different shapes. |
| "The blocks are boring. Every block needs a good visual" | A block is a colour, an object that breaks the edge, and its own shape. A white tile with a grey icon is forbidden. |
| "It needs individuality" | Each product has one thing nobody else has, visible in the first 10 seconds. |
| "It's a world product, not only for one country" | The main image, the first set and the examples are neutral or international. Local content is one of many, not the first. |
| "They just copy the style of the old projects" | A new product gets its own buttons, menus and blocks. Shared components from older products are not carried over by default. |
| "Check everything, not just the one block I asked about" | Shared components (header, sidebar, footer) are checked on every page where they appear. |
| "Don't write 'done' until you have checked it" | "Done" only after a browser or device check, with screenshots. Otherwise "not verified". |
| "Strings inside components again" | No user-facing string in a component. Everything goes through i18n. UI behaviour is never decided by translated text, only by machine codes. |

## Bugs that became rules

- A test store build would have granted Pro for free in release: test stubs exist only outside release builds.
- A corrupt save crashed the launch forever: copy the bad file aside and start clean.
- A translucent sticky header let card decorations show through: sticky headers are opaque.
- One shared slug map broke the second language: slugs are translated, cache keys include the locale.
