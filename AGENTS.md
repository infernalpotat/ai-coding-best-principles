# Maintaining this repository

This checkout authors reusable instructions. The deployable entry point is `global/AGENTS.md`. Changes in this checkout do not authorise a live installation. Keep project decisions, approvals, findings, examples with real data and progress records out of the bundle.

- Read [governance](docs/GOVERNANCE.md), relevant [requirements](docs/REQUIREMENTS.md) and any applicable active plan. Check applicable ADRs and the actual working tree first. Treat any earlier work as intentional. Consult archived plans only when historical evidence is needed.
- Use the approved design scope only. Ask before changing a global rule, template or approval boundary outside it. A proposed improvement grants no authority. Reconcile policies at the source, then adjust routes, tests and the index.
- Before direct edits or indirect writes through Git, tools or formatting, recheck the intended home and checkout under [installation procedures](docs/INSTALLATION.md). Repeat on resume or path changes. Keep active trees fixed. Prepare changes in isolation and require separate authoring and activation approval. On expired authority stop live edits without switching.
- Edit Markdown and standard-library Python. Prefer small cohesive functions and examples, explicit exceptions and precise action verbs. Use synthetic fixtures and disposable installation homes. Never run deployment against an active configuration as part of tests.
- Run `python3 scripts/verify.py` before completion once available. Test changes first. Inspect staged files and keep unrelated work out of commits. Disclose checks that could not run. No blanket suppressions.
- Use task branches from develop, scoped Conventional Commits and relevant record IDs. Preserve main and develop. Push only with permission, seek human approval for integration and keep release publication separate.
- Follow [ADR-0001](docs/adr/0001-bundle.md) for boundaries. The global guide also lives under the global subtree. Its status as a file under review does not grant permissions to change other projects or systems.
