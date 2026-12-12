# Tokens

Three layers. Code references only the second and third. The first lives in one file.

```
primitive      ->  semantic       ->  component
#1C6BFF            --accent           --button-primary-bg
```

## Rules

- If the project already has tokens (Tailwind theme, CSS variables, shadcn variables, Figma variables), map to them. Never add a parallel set.
- 4 to 6 primitive colours per theme are enough for a product. More means the palette has no concept.
- Light and dark are defined together. Dark is not inverted light: surfaces get lighter as they rise, borders get more visible, the accent is slightly desaturated.
- Spacing on a 4 px scale, section rhythm in multiples of 8.
- Radii are concentric: inner radius = outer radius minus padding.
- z-index is a short scale. Nothing above it.
- Final values come from the design file (for Figma: variables), not from memory.

## Minimum semantic set

```css
:root {
  --bg-canvas: ; --bg-surface: ; --bg-elevated: ; --bg-muted: ; --bg-inverse: ;
  --text-primary: ; --text-secondary: ; --text-muted: ; --text-inverse: ; --text-link: ;
  --border-subtle: ; --border-default: ; --border-strong: ; --ring: ;
  --accent: ; --accent-hover: ; --accent-fg: ;
  --success: ; --success-bg: ; --warning: ; --warning-bg: ; --danger: ; --danger-bg: ; --info: ; --info-bg: ;

  --radius-sm: 4px; --radius-md: 8px; --radius-lg: 12px; --radius-xl: 16px;

  --shadow-1: 0 1px 2px rgb(0 0 0 / .06), 0 1px 1px rgb(0 0 0 / .04);
  --shadow-2: 0 4px 12px rgb(0 0 0 / .08), 0 1px 3px rgb(0 0 0 / .06);
  --shadow-3: 0 12px 32px rgb(0 0 0 / .12);

  --z-sticky: 10; --z-dropdown: 20; --z-overlay: 30; --z-modal: 40; --z-toast: 50;

  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
  --ease-in: cubic-bezier(0.4, 0, 1, 1);
  --dur-fast: 120ms; --dur-base: 200ms; --dur-slow: 320ms;
}
```

Tailwind v4: define them in `@theme` and name utilities after the role (`bg-surface`, `text-muted`), never `bg-[#...]`. shadcn: map the semantic tokens onto its variable names; never run two vocabularies in one project.

## Elevation ladder

| Level | Use | Surface | Border | Shadow |
|---|---|---|---|---|
| 0 | cards, rows, panels | surface | subtle | none |
| 1 | hovered card, selected row, sticky header | surface | default | 1 |
| 2 | dropdown, popover, tooltip | elevated | default | 2 |
| 3 | modal, drawer, command menu | elevated | none or subtle | 3 |

Sticky headers are opaque. A translucent header with backdrop blur lets content show through and looks broken.

## Spacing rhythm

| Context | Values |
|---|---|
| Inside a control | 8 / 12 / 16 |
| Related elements (label to input) | 4 / 8 |
| Groups inside a card | 16 / 24 |
| Card padding | 16 dense / 24 default / 32 spacious |
| Between page sections | 48 / 64 / 96 |
