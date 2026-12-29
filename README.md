<p align="center">
  <img src="assets/social-preview.png" alt="UstozFeruz" width="720">
</p>

<p align="center">
  <b>A strict design teacher for AI agents.</b><br>
  Taste rules that remove the generated look, a references-first method, icons and generated images done right, web and dashboard standards, a 12-gate verification bar, a studio workflow, and <code>slop-lint</code>.
</p>

<p align="center">
  <a href="README.ru.md">Русский</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="ACKNOWLEDGMENTS.md">Acknowledgments</a>
</p>

---

*Ustoz* means "teacher" in Uzbek, and Feruz is the author: UstozFeruz is the teacher every agent in the studio was missing. AI agents produce interfaces fast, and you can recognise them from across the room: purple-to-cyan gradients, one gradient word in the headline, emoji icons, three identical glass cards, "Oops! Something went wrong". Then they say "done" without opening a browser.

UstozFeruz is the written standard of a design studio that ships client websites, dashboards, mobile apps and games, turned into skills an agent follows and a checker it runs. It was distilled from about 160 real working sessions and 17 projects: every correction the owner had to repeat became a rule. The bar: **a stranger must not be able to tell the interface was generated.**

## Before and after

The same product idea built the typical generated way, and the way UstozFeruz asks for:

| Typical generated screen | With UstozFeruz |
|---|---|
| <img src="assets/before.png" alt="Generated look: purple gradient, emoji, glass cards" width="420"> | <img src="assets/after.png" alt="Invoices dashboard with real data and one main action" width="420"> |
| `slop_lint.py`: **20 errors, 4 warnings** | `slop_lint.py`: **0 errors, 0 warnings** |

Both pages are in [`examples/`](examples/). They are hand-made to show the difference, not a benchmark of a specific model.

## Install

**Claude Code** (plugin):

```
/plugin marketplace add Feruzbek1619/ustozferuz
/plugin install ustozferuz@ustozferuz
```

**Any other agent** (Codex, Cursor, Gemini CLI): clone the repo and point the agent to [`AGENTS.md`](AGENTS.md), or copy the folders from `skills/`.

**Only the checker:** it is one file with no dependencies.

```bash
curl -O https://raw.githubusercontent.com/Feruzbek1619/ustozferuz/main/skills/agent-verification/scripts/slop_lint.py
python3 slop_lint.py src/
```

## What is inside

| Skill | Use it when |
|---|---|
| [`design-taste`](skills/design-taste/SKILL.md) | Any new screen or redesign. Pick the register (expressive or calm), references first, a design contract, one hero and one main action, a strict spacing system, consistency across every page, a slop catalog, and [real corrections from a studio owner](skills/design-taste/references/owner-feedback.md) with the rules they became. |
| [`visual-assets`](skills/visual-assets/SKILL.md) | Icons, photos, 3D and generated images. One icon set with outline and filled states, no emoji or stickers, no icon on every row, real assets instead of placeholders, nothing drawn in code that pretends to be an object, and a pipeline with [prompt templates](skills/visual-assets/references/prompts.md) for Gemini or any image model. |
| [`web-and-dashboards`](skills/web-and-dashboards/SKILL.md) | Websites, SaaS, admin panels. Discovery before code, three-layer tokens, honest UI ("not in the API, not in the UI"), unhappy states first, dashboards and numbers, forms, i18n and locale formats, HTTP errors, ordered code. |
| [`agent-verification`](skills/agent-verification/SKILL.md) | Before the word "done". 12 gates, screenshots at five widths plus 100 % crops, a full-scope audit of every page and modal, fixing without new breakage, four review lenses with a 0 to 10 score, and an honest report with coverage in numbers. |
| [`studio-workflow`](skills/studio-workflow/SKILL.md) | Working for a design owner. Which rule wins, a fixed protocol, when to ask (one question, one recommendation), staying in scope, fixing a pattern everywhere, turning every correction into a written rule, saving model limits. |

## slop-lint

```
$ python3 skills/agent-verification/scripts/slop_lint.py examples/before.html
examples/before.html:11 ERROR [gradient-text] gradient text; build hierarchy with size and weight instead
examples/before.html:11 ERROR [purple-gradient] purple-to-cyan style gradient, the most common generated look
examples/before.html:13 ERROR [transition-all] transition on all properties; name the properties
examples/before.html:23 ERROR [headline-accent] one word of a headline styled differently
examples/before.html:32 ERROR [banned-cta] button text without verb and object; write 'Save changes', 'Send invoice'
...
FAIL: 20 error(s), 4 warning(s)
```

- Reads HTML, CSS, SCSS, JS, TS, JSX, TSX, Vue, Svelte, Astro and Dart. Skips `node_modules`, `dist`, `build`.
- 30 rules: emoji and Unicode icons, em dashes and arrows, purple gradients (Tailwind classes and real hex hues), gradient text, a styled word in a headline, glass and blobs, `transition: all`, bounce easing, magic z-index, raw hex, off-grid pixels, text under 12 px, too many type sizes, more than two font families, icons mixed from several sets (across the whole project), an icon at the start of every row in a list of five or more, sparkle and magic-wand icons, social networks written as letters, placeholder image services, actions visible only on hover, heavy resting shadows, "Submit" and "OK" buttons, "Oops", marketing filler, lorem ipsum. Run `--list-rules`.
- `--format json` for CI and other agents, `--strict` to fail on warnings, `slop-lint: ignore` on a line to keep a pattern on purpose.
- Python 3.11+, standard library only, MIT.

Use it in CI:

```yaml
- run: python3 slop_lint.py src/
```

## Rules the kit is built on

- **The project's design system wins.** UstozFeruz never invents a competing palette.
- **References before drawing.** Real shipped screens first; copy the structure exactly, swap the content, prove it side by side.
- **Real assets.** The owner's photos, logo and icon set; generated images in one style; never a placeholder or an object drawn in code.
- **Unhappy states first.** Loading, empty, error, overflow, then the happy path.
- **"Done" only after a browser check**, with screenshots. Otherwise "not verified".
- **Check everything,** not only the block that was asked about. One flagged defect means a sweep of the whole product.
- **Every correction becomes a rule,** so the owner never says the same thing twice.

## Works well with

[Tilmoch](https://github.com/Feruzbek1619/tilmoch) for Central Asian localization and [Craftrix Game Kit](https://github.com/Feruzbek1619/craftrix-game-kit) for mobile games. Ideas from other authors are credited in [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md).

## Roadmap

- [ ] More slop-lint rules: cards inside cards, identical card rows
- [ ] A GitHub Action wrapper for slop-lint
- [ ] Screenshot-based checks: edge spacing, clipped text
- [ ] Skill translations into Russian and Uzbek

## Author

**Feruzbek Otaqulov**, product designer and founder of Dasta Creative.
[GitHub](https://github.com/Feruzbek1619) · [Telegram](https://t.me/ustozferuz) · [LinkedIn](https://www.linkedin.com/in/feruzbek-otaqulov-a77213224/) · [YouTube](https://www.youtube.com/@ustozferuz)

MIT License.
