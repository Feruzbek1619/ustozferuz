# Contributing

Thank you for helping. UstozFeruz is useful only if its rules make real screens better, so every change needs evidence.

## Good first contributions

- **A slop pattern you keep seeing.** Open a [rule proposal](https://github.com/Feruzbek1619/ustozferuz/issues/new?template=rule.yml) with a screenshot and the replacement you would use.
- **A correction you keep repeating to your agent.** Add a generic row (what you said, how often, the rule it became) to the contributor table in [`owner-feedback.md`](skills/design-taste/references/owner-feedback.md). No client names or private screenshots.
- **A new slop-lint rule.** Add it to `skills/agent-verification/scripts/slop_lint.py` with a positive and a negative test in `tests/test_slop_lint.py`.
- **A false positive.** If slop-lint flags good code, open a bug with the line. Fewer false alarms matter as much as new rules.
- **A translation** of a skill into Russian or Uzbek, as `SKILL.ru.md` or `SKILL.uz.md` next to the original.

No git needed for text changes: open the file on GitHub, press the pencil icon, edit, then **Propose changes**.

## Rules

- One logical change per pull request.
- Evidence for every rule: before and after screenshots, a shipped product, an accessibility or platform guideline link.
- House style: no em or en dashes, no Unicode arrows, no emoji. Plain short sentences.
- Ideas from others are welcome, rewritten in your own words, with credit in `ACKNOWLEDGMENTS.md`.
- Scripts: Python standard library only, Python 3.11+, with tests.

## Check before sending

```bash
python3 -m unittest discover -s tests
```

CI runs the same tests on Python 3.11 and 3.13.
