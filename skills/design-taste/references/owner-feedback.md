# Real corrections and the rules they became

Every rule below came from a correction a studio owner gave on a real screen, repeated across many projects and sessions, or from a bug found before release. If a rule is broken, the same correction will come again. Quotes are translated from Russian and shortened; harsh words are softened. The column "Seen" is roughly how often the theme came up across about 160 working sessions and 17 projects.

## Taste and quality

| What the owner said | Seen | The rule |
|---|---|---|
| "Work down to the details, to production level" | very often | A first version is a draft. Polish spacing, states, assets and copy before showing anything. |
| "It's raw, empty and unprofessional", "what a mess" | very often | Self-review against the references before showing. Raw or chaotic work is not shown at all. |
| "Don't use the default style, you know me" | often | No library defaults, no template look. Every value comes from the product's tokens and references. |
| "It looks like the 80s and 90s. We need fresh" | often | Compare with products shipped this year, not with what the model remembers. |
| "Boring, I don't want to play / use it" | often | Every screen has a hero and a reason to look. A bare list, an empty white card, text instead of a picture: redo. |
| "The blocks are boring. Every block needs a good visual" | often | Expressive register: a block is a colour, an object that breaks the edge and its own shape. |
| "It needs individuality" | often | Each product has one signature nobody else has, visible in the first 10 seconds. |
| "The one-colour design you make for everybody" | several | A generic minimal look is not "clean", it is the default. Choose a direction from the subject. |
| "More serious" (about a business tool) | several | Calm register: white cards, thin borders, small radii, no pastel filled tiles. |
| "They just copy the style of the old projects" | several | A new product gets its own buttons, menus and blocks. |

## References

| What the owner said | Seen | The rule |
|---|---|---|
| "I sent you reference photos of how it should be" | very often | Open every reference the owner sent before building. Name the reference per block. |
| "Make it exactly like the example I sent" | often | Copy the real structure, order and proportions; swap only colours, texts and photos. Prove it with a side-by-side screenshot. |
| "There are ready solutions. Why do it yourself, it often turns out awful" | often | Shipped references first, then ready code and kits, then your own. |
| "Don't build what's in your head, build it by the rules" | often | No screen from memory. Every block has a reference or a rule behind it. |
| "Search for references on the internet first" | several | Research before generating or drawing: galleries, competitors, store tops, ad libraries. |
| "Did you even look at my references?" | several | Read the whole task pack (spec, art docs, every image and link) before the first screen. |

## Spacing, sizes and consistency

| What the owner said | Seen | The rule |
|---|---|---|
| "The radius is not the same everywhere", "photo sizes differ in the cards" | very often | One radius, one image size, one padding per kind of element on every page. Audit them all. |
| "It's pressed at the bottom, and at the top, right, left" | often | Edge 24, between blocks 32. Nothing touches an edge or a neighbour. |
| "Give it a bit of space on all sides" | often | Equal breathing room on all four sides of every element and popup. |
| "Look at the spacing, how the fonts sit, the sizes" | often | A small fixed set of type sizes, groups with smaller gaps inside than between. |
| "Icons are cut off", "text sits right against the edge" | several | Check every element at 100 % zoom in every language; nothing is clipped by its container. |
| "You put it in one place only. Put it everywhere" | often | Fix the pattern across the whole product in one pass, then list where else it was found. |
| "There are lots of such places in your work" | several | One flagged defect means a sweep for the same defect on every screen. |
| "Check the buttons, spacing and fonts everywhere" | often | Buttons, inputs, cards, tabs and titles are identical on every page. |

## Type and motion

| What the owner said | Seen | The rule |
|---|---|---|
| "The font will be X. Make one font family system everywhere" | often | One font system (1 or 2 families), defined once in tokens. |
| "Bring back the font that was there before" | several | Never change a typeface unasked. |
| "When I tap the question it opens abruptly. A bit of smoothness" | several | State changes get a short ease-out transition (150 to 250 ms). |
| "Not so much spinning, one second is enough" | several | Motion is short and serious. No long, looping or decorative animation. |
| "Make them darker, they are not visible" | several | Body text 4.5:1 contrast at least; grey hints are not lighter than the token allows. |
| "No such texts on photos" | several | Text does not sit on photos. If it must, a calm area and a scrim. |

## Icons, images and 3D

| What the owner said | Seen | The rule |
|---|---|---|
| "Why did you put SVG without asking? I sent you photos" | very often | Supplied assets are used as supplied. Never substitute your own drawing. |
| "Use their logo everywhere a logo should be" | often | The real brand logo in every logo slot. |
| "Why such cheap 3D?" | often | 3D is generated professionally from references, approved, then built. Cheap or flat 3D is not shipped. |
| "You have access to Gemini, generate it there" | often | Heroes, banners, 3D items and app icons are generated in an image model in one style, never drawn in code. |
| "Take ready icons and fonts from libraries. Don't make them yourself" | several | Icons from the one approved set or library. Never hand-drawn. |
| "I gave you the icon set" | several | Only the owner's icon set. If no icon fits, ask with options. |
| "No stickers, no emoji, only the icon set" | several | Emoji and stickers never appear in UI or content. |
| "No stickers and no AI-looking icons" | several | No sparkles, magic wands or robot heads. One style per screen. |
| "Put icons a human understands", "make them more minimal, they're scary" | several | Icons are clear, minimal, one stroke, and match their meaning. |
| "Filled when selected, stroke when not" | several | Outline idle, filled active, the same rule everywhere. |
| "Don't put an icon on every line" | several | Icons only where they speed up recognition. Never on every row, heading or bullet. |
| "The food is not in the middle, the person is cut off" | several | Subject centred and whole; one crop and size per grid. |
| "Drawn in code pretending to be an object is forbidden" | several | Dice, coins, wheels and cards are real renders or photos. |
| "Dishes only as photos from the internet" | several | Real-world things are free-licence photos, credited. |

## Logic and UX

| What the owner said | Seen | The rule |
|---|---|---|
| "Think logically, a person will get confused" | very often | Think like a product manager: one main action, a clear path, nothing that needs explaining. |
| "A pile of blocks, a person doesn't understand" | often | Fewer blocks, details behind a tap, no duplicated numbers. |
| "First a white screen appears. Fix it" | often | No blank or white flash: preload, skeletons shaped like the final layout. |
| "Too many functions, players will get confused" | several | Settings out of pause; pause holds only Continue, Restart, Menu. |
| "The button stayed at the bottom, the player won't scroll every time" | several | Primary action fixed within reach. |
| "Don't fill it in automatically. Ask" | several | No invented names or data. Ask in one dialog at the moment the data is needed. |
| "I tossed the coin, it shows it, and so what?" | several | Before an action show what is decided; after it, what happened and what to do next. |
| "Not in one long row" | several | Long choices are one row opening a sheet with search. At most 6 options in a row. |
| "Find the design errors and fix them, don't change the logic" | often | Design fixes never touch behaviour. |
| "I told you, no phone version, only web. How many times?" | often | Stay inside the stated scope: platform, pages, languages. |
| "It's a world product, not only for one country" | several | Main images and first content are international; local content is one theme among many. |

## Verification and honesty

| What the owner said | Seen | The rule |
|---|---|---|
| "Check all buttons through a real browser, click them yourself" | very often | Test like a user: every page, button, tab, modal and role, in a real browser or device. |
| "Show it locally", "check before showing, everything differs" | very often | Look at your own screenshots before the owner does. |
| "Did you really check everything? Nothing skipped?" | often | The report says what was covered (N of M screens) and what was not. |
| "Don't say it works until you ran it" | often | "Done" only after a run. Otherwise "not verified". |
| "Check every screen as a professional UI/UX designer" | often | Every screen against the hierarchy check in `layout.md`, at 100 % zoom. |
| "Take screenshots at 1920 width" | several | Desktop checks at the owner's real screen width, not only 1440. |
| "Update the build, I want to check the latest version" | often | The owner always gets the newest build or preview link with the report. |

## Working together

| What the owner said | Seen | The rule |
|---|---|---|
| "Such mistakes must not happen. Write it into the skill" | often | Every correction becomes a written rule the same turn. |
| "Why are you making decisions? I sent you the style" | often | No decisions the brief already made; no swapped assets, no invented features. |
| "You don't take all my wishes into account" | several | Turn every batch of remarks into a numbered list and close every item. |
| "Use cheap agents for simple tasks, don't waste limits" | often | Strong model for decisions and acceptance; routine to cheaper models. |
| "Keep working until it's finished" | often | After approval, work to the end; doubts go into the status, not into questions. |
| "Strictly by the skills" | often | Load the owner's skills before the first screen and follow them literally. |

## Bugs that became rules

- A test store build would have granted Pro for free in release: test stubs exist only outside release builds.
- A corrupt save crashed the launch forever: copy the bad file aside and start clean.
- A translucent sticky header let card decorations show through: sticky headers are opaque.
- One shared slug map broke the second language: slugs are translated, cache keys include the locale.
- A demo fallback flashed wrong numbers before real data arrived: no mock data over a real backend; show a skeleton, then an error.
- UI behaviour was decided by a translated string and broke in the second language: branch on machine codes, never on text.
- A fix in one place broke two others: read related files first, verify the repro flow plus one neighbouring flow.

## Share a correction you keep repeating

If you keep telling your agent the same thing about design ("stop putting an icon on every line", "use the reference, do not invent"), open a pull request that adds a row to the contributor table below. Keep it generic: no client names, no screenshots of private work, no real project data. House style: plain hyphens, no emoji, no em or en dashes. Say how often you have given the correction, in the same words the tables above use (very often, often, several), and write the rule the correction became in one short sentence. One correction per pull request. Rows already in the tables above need no duplicate.

| What you said | Seen | Rule |
|---|---|---|
| "Stop making three identical cards" | often | Three identical cards are a default, not a design. Vary the format to fit the content: a table, a split row, inline metrics, or one statement plus a list. |
| "Why is one word in the headline a different colour?" | often | Build hierarchy with size and weight, at least a 1.5x jump. One coloured or gradient word in a headline is a generated look, unless the brand asks for it. |
