# Type and motion

## Type decisions

1. **Families:** one or two. If two, obviously different (serif display + sans UI, or geometric display + humanist body). Three is a defect.
2. **Roles:** display, heading, body, UI label, numeric, code.
3. **Scale ratio:** 1.2 to 1.25 for dense product UI, 1.25 to 1.333 for marketing.
4. **Measure:** 60 to 75 characters for body text.
5. **Weights:** at most 3 per family.

| Token | Size / line | Use |
|---|---|---|
| display | 40 / 44, tracking -0.02em | hero, once per page |
| h1 | 32 / 40 | page title |
| h2 | 24 / 32 | section |
| h3 | 20 / 28 | card title |
| body-lg | 18 / 28 | lead paragraph |
| body | 16 / 24 | default |
| body-sm | 14 / 20 | secondary, table cells |
| caption | 12 / 16 | meta, helper text |

Mobile: display 32 / 36, h1 28 / 34.

Rules:
- Headings `text-wrap: balance`, paragraphs `text-wrap: pretty`.
- Negative letter-spacing only above 24 px. Never positive tracking on sentence case.
- Line height never below 1.1 on display, never below 1.4 on body.
- Numbers: `font-variant-numeric: tabular-nums` in tables, KPIs, prices, timers. Same decimals in a column. Currency as a separate muted token.
- Long IDs and URLs: `overflow-wrap: anywhere` and a copy action.
- **Script coverage is mandatory.** For Cyrillic and Central Asian languages check the font has the needed letters before choosing it (for example Ғ Қ Ў Ҳ, Kazakh Ә Ө Ү Ұ Ң І, Uzbek Latin Oʻ Gʻ). Families with wide coverage: Inter, Manrope, Golos Text, Onest, IBM Plex Sans, Source Serif 4, Rubik, Nunito, Montserrat.
- Translations are longer: Russian is 10 to 30 % longer than English, Uzbek Latin often longer still. Test the longest language in every label, button and tab.

Greenfield pairings that do not read as default:

| Direction | Display | Body / UI |
|---|---|---|
| Editorial | Fraunces, Newsreader, Source Serif 4 | Geist, IBM Plex Sans, Manrope |
| Fintech, analytics | Geist, Sora, Onest | Geist |
| Warm, local brand | Bricolage Grotesque, Instrument Sans | Instrument Sans, Golos Text |
| Industrial tools | Archivo | Archivo, Public Sans |
| Casual game UI | Nunito, Baloo 2, Rubik | Nunito, Rubik |

## Motion

Motion answers a user action or keeps spatial continuity. Decoration is not a reason.

| Animate | Do not animate |
|---|---|
| Press and selection feedback | Typing, keyboard navigation, command menu results |
| Overlays entering from their trigger | Page load stagger |
| User-initiated height change | Every section on scroll |
| Reorder, drag, swipe | Hover that moves or resizes |
| Progress above 1 s | Dashboard numbers counting up |
| One hero moment on a marketing page | Particles, blobs, parallax |

- **Allowed properties:** transform, opacity, clip-path, blur up to 8 px, colours, small shadows. **Forbidden:** width, height, top, left, margin, padding, font-size, `transition: all`.
- **Curves:** enter `cubic-bezier(0.22, 1, 0.36, 1)`, exit `cubic-bezier(0.4, 0, 1, 1)`, move `cubic-bezier(0.65, 0, 0.35, 1)`.
- **Durations:** 120 ms colour and opacity, 200 ms buttons and menus, 320 ms modals and drawers. Exit 20 to 40 % shorter than enter. Nothing above 400 ms in app UI.
- **Springs** only for drag, swipe and game UI. No overshoot on anything with text.
- Every animation is interruptible. Never block input with an animation that cannot be skipped.
- **Reduced motion** is mandatory: under `prefers-reduced-motion` (or the OS setting on mobile) switch to opacity only or instant.

```css
@media (prefers-reduced-motion: reduce) {
  * { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}
```
