# AGENTS.md

Instructions for AI coding agents (Claude Code, Codex, Cursor, Gemini CLI and others) working **on** this repository or **using** its skills.

## Using UstozFeruz in a project

- Skills are in `skills/<name>/SKILL.md`. Read the one that matches the task and load its `references/` only when needed.
- New screen or redesign: `design-taste`. Icons, photos, 3D or generated images: `visual-assets`. Website, web app or dashboard: `web-and-dashboards`. Before saying "done" or when auditing: `agent-verification`. At the start of client or studio work and whenever the owner gives a correction: `studio-workflow`.
- The project's own design system, `CLAUDE.md` and rules win over these skills.
- Before delivery run `skills/agent-verification/scripts/slop_lint.py` on the changed files and report the result.
- Say "done" only after a browser or device check with screenshots. Otherwise write "not verified" and name what was skipped.
- Push, deploy, publish, payments, keys and accounts: only on the human's explicit word.

## Working on this repository

- Scripts stay dependency-free (Python standard library, Python 3.11+).
- House style: no em or en dashes, no Unicode arrows, no emoji in skills and docs (`examples/before.html` is the one deliberate exception). The test checks it.
- Ideas from other authors are rewritten in our own words and credited in `ACKNOWLEDGMENTS.md`. Never paste text from a source whose license does not allow it.
- No private data: client names, local paths, account IDs, emails, keys.
- After any change run:
  ```bash
  python3 -m unittest discover -s tests
  ```
- A new slop-lint rule comes with a positive and a negative test.
- Respect [`SCOPE.md`](SCOPE.md). Add a line to `CHANGELOG.md` for user-visible changes.
