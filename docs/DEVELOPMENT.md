# Local development

Use Linux with Git, a local filesystem supporting symlinks and flock, and CPython 3.11+. Python 3.14 is the verified environment. The repository uses the standard library for normal operation. There is no compilation step or package installation for normal checks. Run `python3 -B scripts/verify.py` at the root. See [testing](TESTING.md) for optional instrumentation and scope.

Read [governance](GOVERNANCE.md), [architecture](ARCHITECTURE.md) and the [index](REQUIREMENTS.md) before edits. Work in task branches from develop. Preserve staged selections, use scoped Conventional Commits, keep consent records local and include applicable IDs. No standing push policy. Review and squash only after authorisation.

## Maintaining the bundle

- Keep global content generic and Markdown-only. Add authorised filenames to the sorted bundle.json allowlist. Give each topic a global route and index owner. For new categories adapt the routing and inventory tests with independent review.
- Use one title, balanced triple-backtick fences, pipe-delimited tables, inline relative links to files and secure external links. The validator targets these conventions. Check link text and version-specific advice manually.
- Extend the stable ID sequence without renumbering existing entries. Keep changing details in the linked owner. Review the decision cases whenever a rule changes. Explain any adjusted checks in the same logical commit.
- Use UTF-8, four spaces for Python blocks and descriptive names. Build all worktree-specific data outside the payload. Roll out only via the [deployment procedure](INSTALLATION.md).

Development operations are offline. Never use the live Codex home for a fixture. Tests create temporary examples and no external accounts, paid services or agent sessions.
