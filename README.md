# AI Coding Best Principles

This library gives coding agents a shared set of engineering rules and tells them when to consult the project owner. The [global guide](global/AGENTS.md) routes tasks to 25 focused standards. Its 24 templates cover local decisions, work in progress, verification and releases. The [release verification record](global/templates/RELEASE_VERIFICATION.md) keeps technical evidence separate from [release notes](global/templates/RELEASE_NOTES.md) for users.

The [communication guide](global/standards/workflow/communication.md) helps agents explain what changed, why it matters and when you need to make a decision. It starts with plain language and gives you more technical detail when you ask.

## Review the implementation

1. Start with the [requirements index](docs/REQUIREMENTS.md). Each group of decisions links to its detailed rule. Use the IDs to follow a decision through review.
2. For council changes, read the relevant phase of [PLAN-0002](docs/plans/PLAN-0002.md). Consult [PLAN-0001](docs/plans/PLAN-0001.md) only for historical evidence.
3. Check the approval table in the [global guide](global/AGENTS.md). For example, follow `DEBT-001` to the [technical debt standard](global/standards/quality/technical-debt.md) and the [project record template](global/templates/TECH_DEBT.md). Accepting one compromise gives no permission to expand it.

## What belongs where

| Location | Purpose |
|---|---|
| [Repository instructions](AGENTS.md) | How to maintain this checkout under the [governance policy](docs/GOVERNANCE.md) |
| `global/` | Reusable Markdown files listed in the [bundle inventory](bundle.json). Keep the guide and its linked files together. |
| [Project instructions template](global/templates/PROJECT_AGENTS.md) | Starting point for a project's own conventions, commands and constraints |
| `docs/` | This library's [architecture](docs/ARCHITECTURE.md), [development process](docs/DEVELOPMENT.md) and local records |

## Verify locally

Run the standard checks from the checkout root on Linux with Python 3.11 or later and Git on the command path. Standard needs no third-party Python packages.

```bash
python3 -B scripts/verify.py
```

The [verification strategy](docs/TESTING.md) explains coverage and behavioural review. The [installation guide](docs/INSTALLATION.md) includes a disposable rehearsal, previews and rollback. Live activation requires separate approval.

See [VERSION](VERSION) for the development version and the [roadmap](ROADMAP.md) for release criteria and deferred technology profiles.

## Licensing

You can build commercial products, keep internal adaptations private and charge for professional services. You can use completed project documents under your own terms. You cannot sell the standards themselves or put modified versions behind a paywall.

- **Standards, templates and documentation** use [CC BY-NC-SA 4.0](LICENSES/CC-BY-NC-SA-4.0.txt) with [additional permissions](LICENSES/ADDITIONAL-PERMISSIONS.md). If you bundle the standards with a paid product, make the exact included version separately available for free.
- **Python tooling and tests** use the [MIT License](LICENSES/MIT.txt).

See the [licence map](LICENSE) for scope and attribution. Before submitting changes, check that you can offer them under the terms for those files, including the additional permissions where applicable. [ADR-0002](docs/adr/0002-licensing-strategy.md) explains the decision.
