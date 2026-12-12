<p align="center">
  <img src="assets/social-preview.png" alt="Ustoz" width="720">
</p>

<p align="center">
  <b>A strict design teacher for AI agents.</b><br>
  Taste rules that remove the generated look, web and dashboard standards, a 12-gate verification bar, and <code>slop-lint</code>.
</p>

<p align="center">
  <a href="README.ru.md">Русский</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="ACKNOWLEDGMENTS.md">Acknowledgments</a>
</p>

---

*Ustoz* means "teacher" in Uzbek. AI agents produce interfaces fast, and you can recognise them from across the room: purple-to-cyan gradients, one gradient word in the headline, emoji icons, three identical glass cards, "Oops! Something went wrong". Then they say "done" without opening a browser.

Ustoz is the written standard of a design studio that ships client websites, dashboards and mobile products, turned into skills an agent follows and a checker it runs. The bar: **a stranger must not be able to tell the interface was generated.**

## Before and after

The same product idea built the typical generated way, and the way Ustoz asks for:

| Typical generated screen | With Ustoz |
|---|---|
| <img src="assets/before.png" alt="Generated look: purple gradient, emoji, glass cards" width="420"> | <img src="assets/after.png" alt="Invoices dashboard with real data and one main action" width="420"> |
| `slop_lint.py`: **20 errors, 4 warnings** | `slop_lint.py`: **0 errors, 0 warnings** |

Both pages are in [`examples/`](examples/). They are hand-made to show the difference, not a benchmark of a specific model.

## Install

**Claude Code** (plugin):

```
/plugin marketplace add Feruzbek1619/ustoz
/plugin install ustoz@ustoz
```

**Any other agent** (Codex, Cursor, Gemini CLI): clone the repo and point the agent to [`AGENTS.md`](AGENTS.md), or copy the folders from `skills/`.

**Only the checker:** it is one file with no dependencies.

```bash
curl -O https://raw.githubusercontent.com/Feruzbek1619/ustoz/main/skills/agent-verification/scripts/slop_lint.py
python3 slop_lint.py src/
```

## What is inside

| Skill | Use it when |
|---|---|
| [`design-taste`](skills/design-taste/SKILL.md) | Any new screen or redesign. References first, a design contract, one hero and one main action, a slop catalog with a replacement for every pattern, and [real corrections from a studio owner](skills/design-taste/references/owner-feedback.md) with the rules they became. |
| [`web-and-dashboards`](skills/web-and-dashboards/SKILL.md) | Websites, SaaS, admin panels. Discovery before code, three-layer tokens, unhappy states first, dashboards and numbers, forms, i18n and locale formats, HTTP errors, ordered code. |
| [`agent-verification`](skills/agent-verification/SKILL.md) | Before the word "done". 12 gates, screenshots at four widths, a full-scope audit of every page and modal, four review lenses with a 0 to 10 score, and an honest report. |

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
- 22 rules: emoji and Unicode icons, em dashes and arrows, purple gradients (Tailwind classes and real hex hues), gradient text, a styled word in a headline, glass and blobs, `transition: all`, bounce easing, magic z-index, raw hex, off-grid pixels, text under 12 px, too many type sizes, "Submit" and "OK" buttons, "Oops", marketing filler, lorem ipsum. Run `--list-rules`.
- `--format json` for CI and other agents, `--strict` to fail on warnings, `slop-lint: ignore` on a line to keep a pattern on purpose.
- Python 3.11+, standard library only, MIT.

Use it in CI:

```yaml
- run: python3 slop_lint.py src/
```

## Rules the kit is built on

- **The project's design system wins.** Ustoz never invents a competing palette.
- **References before drawing.** Real shipped screens first, then code.
- **Unhappy states first.** Loading, empty, error, overflow, then the happy path.
- **"Done" only after a browser check**, with screenshots. Otherwise "not verified".
- **Check everything,** not only the block that was asked about.

## Works well with

[Tilmoch](https://github.com/Feruzbek1619/tilmoch) for Central Asian localization and [Craftrix Game Kit](https://github.com/Feruzbek1619/craftrix-game-kit) for mobile games. Ideas from other authors are credited in [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md).

## Roadmap

- [ ] More slop-lint rules: cards inside cards, identical card rows, icon set mixing
- [ ] A GitHub Action wrapper for slop-lint
- [ ] Screenshot-based checks: edge spacing, clipped text
- [ ] Skill translations into Russian and Uzbek

## Author

**Feruzbek Otaqulov**, product designer and founder of Dasta Creative.
[GitHub](https://github.com/Feruzbek1619) · [Telegram](https://t.me/ustozferuz) · [LinkedIn](https://www.linkedin.com/in/feruzbek-otaqulov-a77213224/) · [YouTube](https://www.youtube.com/@ustozferuz)

MIT License.
