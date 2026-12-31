# Linux development and execution

Default to Linux unless the project specifies otherwise. Inspect relevant distribution, architecture, filesystem, shell, package manager, toolchains, runtimes, sandbox, desktop and hardware before relying on them. Prefer capability checks. Assume no particular distribution, service manager or graphical session. Verify changing details against current platform documentation.

## Portability and boundaries

| Project | Approach |
|---|---|
| Personal utility or Linux integration | Use suitable native capabilities. Avoid speculative abstractions. |
| Possible future distribution | Prefer equally suitable portable APIs and native path libraries. |
| Likely public distribution | Compare portability, installation and packaging during [stack selection](../engineering/technology-selection.md). |
| Confirmed additional target | Assess gaps before restructuring. Define supported contracts and native checks for each platform. |

Keep domain logic independent. Encapsulate isolated differences locally. Centralise recurring system interactions and use shared contracts for genuinely different implementations. Avoid scattered platform tests. Document inherent dependencies, justify significant optimisations with evidence and consult on consequential trade-offs. For Windows verify native paths, case, permissions, file replacement, process behaviour and packaging. Propose further global profiles only when needed and obtain approval first.

## Setup and permissions

Prefer, in order, compatible project tooling, project-local dependencies and isolated environments, compatible existing user tools, justified reproducible containers, new user tools, then system installations. Respect project conventions, dependency gates and reproducibility. Document a fresh checkout setup, supported toolchains, prerequisites, verification command and actionable failure diagnostics locally. Keep generated output separate where practical.

| Need | Action |
|---|---|
| Discover versions or test changes | Inspect relevant capabilities. Use disposable environments and isolated homes. |
| Install approved project dependencies | Stay local within approved scope. Assess conflicts, alternatives and missing or incompatible tooling. Significant dependencies require approval and a local ADR. |
| Install globally available user tools, even without root | Obtain explicit owner approval first. |
| Change system packages, services, global configuration, shell profiles, persistent environment, permissions or ownership outside scope, or elevate privileges | Explain need and effects and obtain prior approval. Prefer ordinary user execution. Justify unavoidable privileges. |

## Storage and recovery

Follow the [XDG specification](https://specifications.freedesktop.org/basedir/latest/) for applicable applications. Honour configured absolute locations. Ignore relative values with appropriate diagnostics. Use defined defaults for absent or empty settings without routine warnings. These discovery rules do not override [explicit storage choices](../engineering/configuration.md). Document justified exceptions for portable or sandboxed applications, framework constraints or explicit user choices.

| Contents | Location | Default |
|---|---|---|
| Preferences | XDG_CONFIG_HOME | ~/.config |
| Persistent application data | XDG_DATA_HOME | ~/.local/share |
| Logs, history and session state | XDG_STATE_HOME | ~/.local/state |
| Regenerable cache only | XDG_CACHE_HOME | ~/.cache |
| Sockets and runtime locks | XDG_RUNTIME_DIR | No fixed default. If absent, warn and establish a secure equivalent with required ownership, access and lifetime guarantees or suspend dependent features. |
| User executables | Approved user location | ~/.local/bin |
| User documents | User-selected destination | Preserve the user's choice. |

Avoid unnecessary home-directory entries, machine-specific paths and working-directory dependencies for installed resources. Quote arguments, avoid shell interpolation of untrusted values and test spaces, Unicode and case-sensitive names. Check symlink targets before destructive operations. Use secure temporary storage and clean up only owned files. Stage replacements on the destination filesystem. Preserve required ownership, permissions and metadata. Assess atomicity and crash durability separately.

Cache deletion must be harmless. Never silently relocate existing data. Apply [migration and recovery rules](../engineering/error-handling.md) and preserve user content through upgrades, recovery and uninstallation.

## Desktop and distribution

For actual supported sessions assess Wayland or X11, scaling, multiple monitors, themes, accessibility, keyboard and relevant pointing devices, graphics backends and drivers. Check launchers, icons, associations, clipboard, dialogs, sandbox portals, interruption and session recovery where applicable. State minimum hardware, fallback behaviour and limitations.

| Distribution need | Options to evaluate |
|---|---|
| Developers, ecosystem tools or libraries | Source or language registry |
| Simple utility or bundled resources | Standalone executable or portable archive |
| Downloadable desktop app or managed desktop runtime | AppImage or Flatpak |
| Distribution integration | Native packages |
| Services and reproducible environments | Container images |

Compare viable alternatives by audience, architectures, installation, dependencies, size, integration, sandboxing, updates, rollback, licensing, maintenance and build/test infrastructure. Recommend with reasons and record significant decisions in a local ADR.

## Compatibility evidence

Record local targets and minimum versions. Distinguish intended design, verified environments and supported commitments. Flag experimental limitations, unsupported targets and deprecated support scheduled for withdrawal. Reassess after material dependency or toolchain changes.

- Test supported toolchain versions. Verify personal tools locally. For distribution test representative supported environments and the actual package. Check installation, permissions, missing configuration, bounded logs, shutdown and cleanup in isolation.
- Verify each supported OS natively, including representative desktop sessions and hardware where relevant. Cross-compilation alone establishes no runtime compatibility.
- Without display, hardware or a target runner, run available deterministic checks. Report exactly what ran and disclose remaining gaps, including on supported targets.

## Related guidance

[User interfaces](../engineering/user-interfaces.md) · [Releases](../workflow/releases.md) · [Security and privacy](../engineering/security.md) · [Approval gates](../../AGENTS.md)
