# Anti-slop catalog

Format: what to reject, then what to do instead. Each rule is deterministic: if the pattern is present and the brief did not ask for it, it is a defect. The brief wins: if a client asks for glassmorphism, build glassmorphism well. Where the brief leaves an axis free, never spend that freedom on a default from this list.

Codes in brackets are the `slop_lint.py` rules that catch the pattern automatically.

## A. Colour and surfaces

| Reject | Instead |
|---|---|
| Purple-to-cyan, pink-to-blue, "aurora" gradients `[purple-gradient]` | One hue family with luminance steps. A gradient only as one intentional focal element, at most one per page. |
| Neon glow as hover or focus | One border or surface step up. Focus ring: 2 px solid on the ring token. |
| Blurred background blobs, mesh backgrounds `[blob]` | Flat canvas. If texture is needed: 2 to 4 % noise or a 1 px grid, never a blob. |
| Glassmorphism as the default card `[glass]` | Opaque surface with a 1 px subtle border. Backdrop blur only for overlays over media. |
| Cream `#F4F1EA` with terracotta `#D97757` and a serif display `[default-combo]` | A palette grounded in the subject's materials. This exact combination is a known model default. |
| Near-black `#0B0B0B` with one acid accent | Choose the dark base from the brand hue and name it. |
| The same grey shadow under every card | Elevation scale: level 0 border only, level 1 subtle shadow, level 2 overlays. |
| Coloured left or top stripe on cards as accent | Status shown by icon, label and tint. |
| Colour as the only carrier of meaning | Icon or text plus colour. Always. |
| Library default colours (`blue-500`, `gray-300`, `slate-*`) `[default-palette]` | Semantic tokens of this product. |

## B. Typography

| Reject | Instead |
|---|---|
| Inter, Roboto, Arial or Space Grotesk chosen without a reason on a new product | A deliberate pairing: a display face with character and a legible UI face. Keep the project's font if it already has one. |
| Gradient text, italics or another colour on one word of a headline `[headline-accent]` `[gradient-text]` | Hierarchy by size jump (at least 1.5x), weight contrast, tight tracking on large display. |
| ALL CAPS eyebrow over every heading `[caps-eyebrow]` | Sentence case. Labels only when they carry real metadata. |
| "01 / 02 / 03" on non-sequential content | Numbers only for real sequences. |
| Meta strings joined by middle dots | Separate elements with spacing or a small divider. |
| Monospace for every small label | Monospace only for code, IDs, hashes, tabular numbers. |
| Body lines longer than 80 characters | 60 to 75 characters, balanced headings, pretty paragraphs. |
| Arrow characters glued to link or button text `[dash-arrow]` | An SVG arrow icon with `aria-hidden`, or no arrow. |
| Text smaller than 12 px `[tiny-text]`, more sizes than the scale `[type-scale]` | A scale of 6 to 8 steps; at most 5 sizes on one screen. |

## C. Layout

| Reject | Instead |
|---|---|
| Three identical cards as the only way to present features | Mixed formats: a table, a split row, inline metrics, one statement plus a list. |
| Bento grid without a content reason | Cells sized by importance. If every cell weighs the same, use a list. |
| Cards inside cards | One container level. Group with whitespace and a heading. |
| The same radius on every nested element | Concentric radii: outer = inner + padding. |
| Pill buttons by default | Radius from the component token. Pills only when the whole system is pill-based. |
| Hero = big number + small label + stats row + gradient | Open with the subject's most characteristic artifact: the product, a live demo, real data, a strong headline. |
| Everything centred | An alignment rule stated in the contract (usually left for apps). |
| Decorative dividers, borders, badges with no information | Remove them. Structure must carry information. |

## D. Icons and images

| Reject | Instead |
|---|---|
| Emoji as icons, bullets or status `[emoji]` | One SVG set, 1.5 to 1.75 px stroke, sizes 16 / 20 / 24, `aria-hidden` with a text label. |
| Unicode symbols as icons (check, cross, star, chevron) `[unicode-icon]` | SVG icons from the same set. |
| Stickers and "AI" icons (sparkles, magic wand) | A concrete icon for the action: lock, crown, bell, repeat. |
| Mixed icon sets | One set per product. |
| Cartoon illustrations in empty states of serious tools | Short text, one action, an optional small monochrome icon. |
| Abstract 3D blobs as hero art | Real product imagery, a photo, a typographic hero, a diagram of the real thing. |

## E. Code

| Reject | Instead |
|---|---|
| Raw hex in class names or inline style `[raw-hex]` | Semantic token: `bg-surface`, `text-muted`, `var(--accent)`. |
| Off-grid arbitrary values `p-[13px]` `[off-grid]` | The 4 px scale. |
| `z-[9999]` `[magic-z]` | A z-index scale: sticky, dropdown, overlay, modal, toast. Nothing above 50 (or the project's own scale). |
| `transition: all` `[transition-all]` | Named properties: colours, transform, opacity. |
| Bounce or elastic easing `[bounce]` | `cubic-bezier(0.22, 1, 0.36, 1)` to enter, `cubic-bezier(0.4, 0, 1, 1)` to exit. Springs only for drag and gestures. |
| Every section fading up on scroll, stagger on page load | At most one orchestrated moment per page. Nothing on load in app UI. |
| Hover that changes size, weight or layout | Hover changes colour or border by one step. Press may scale to 0.98. |
| No pointer cursor, no visible focus | Both on every interactive element. |

## F. Copy

| Reject | Instead |
|---|---|
| "Submit", "OK", "Proceed", "Click here" `[banned-cta]` | Verb plus object: "Save changes", "Send invoice", "Create project". |
| "Oops! Something went wrong" `[oops]` | What failed and how to recover: "Payment did not go through. Check the card and try again." |
| "Unlock", "Seamless", "Elevate", "Welcome to the future of" `[hype]` | One plain sentence about what the product does. |
| Lorem ipsum `[lorem]` | Real copy in the product's language. |
