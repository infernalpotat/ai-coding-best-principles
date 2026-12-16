# Linux development and execution

Use for Linux targets and local development. Establish the actual distribution, architecture, shell, toolchain and packaging environment. Never assume a distribution-specific package manager or desktop session.

## Mandatory boundaries

- Use user-scoped paths and explicit destinations. No system-wide install, permission change, edits to shell profiles or elevated access without approval. Prefer isolated project tooling.
- Keep source, configuration, persistent user data, regenerable cache and runtime files distinct. Respect applicable desktop conventions and configured XDG locations. Use the project's native path APIs.
- Quote path arguments, handle spaces, case-sensitive names and Unicode. Avoid shell interpolation of untrusted values. Verify link targets before destructive operations.
- Preserve original data and metadata where required. Keep temporary replacements on the destination filesystem. Account separately for atomic replacement and crash durability.

## Decisions

| Target | Action |
|---|---|
| Local utility | Keep setup small. Document runtime prerequisites and failure modes. |
| Linux desktop | Check display, graphics, input, scaling and accessibility against actual supported sessions. |
| Likely distribution | Evaluate portable APIs for filesystem, paths, graphics and packaging when costs are justified. |
| Approved Windows target | Verify native path, case, process, file replacement, permissions and packaging assumptions on that platform. |
| No display or hardware | Run deterministic non-graphical checks. Disclose outstanding integration verification. |

## Verification

Document a fresh checkout setup and verification command. Confirm permissions, clean shutdown, missing configuration, bounded logging and safe cleanup in an isolated home. Test under supported toolchain versions. Keep platform-dependent operations behind meaningful boundaries. Report actual environments tested. Consult current distribution and platform documentation for changing behaviours.

## Related guidance

[Technology selection](../engineering/technology-selection.md) · [Security and privacy](../engineering/security.md) · [Approval gates](../../AGENTS.md)
