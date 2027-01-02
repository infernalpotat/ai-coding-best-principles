# Planning and continuity

## Minimum process

Classify project and task before decomposition. Combine related work across sessions. Small means local and well understood. Standard coordinates related behaviours with established tools. Substantial triggers include major refactoring, significant architecture or dependencies, substantial cross-subsystem work, distribution changes, sustained milestones or materially interdependent stages.

| Factor | Minimum effect |
|---|---|
| Project | Preserve standing duties for architecture, documentation, glossary, debt, diagnostics, security and verification infrastructure. |
| Task | Scale planning, checkpoints, commits, architecture updates, checks and review to the combined outcome. |
| Operation | Apply the highest credible risk to safeguards, consultation, verification and recovery at any size. |

Combine the task matrix with milestone, specialist and approval gates. A low-risk typo in a substantial project can proceed autonomously. New user settings still need approval.

| Task | Low · easily reversible | Moderate · known recovery | High · data, compatibility or security at risk | Critical · severe or irreversible harm |
|---|---|---|---|---|
| Small or Standard | Autonomous | Inform first | Consult | Formal approval |
| Substantial | Approved plan | Approved plan | Enhanced plan | Enhanced plan and formal approval |

Autonomous includes verification and reporting. Inform explains approach and risk before acting. Consult compares options and mitigations and waits for approval. Formal approval documents informed consent for the specific operation. Separate gates always apply.

Agree acceptance collaboratively. Obtain approval for a substantial [local plan](../../templates/IMPLEMENTATION_PLAN.md) with scope, exclusions, stack, architecture, dependencies, alternatives, rationale, risks, tests and commit boundaries. Specify success, failure, cancellation, partial completion, rollback, irreversible effects and recovery. Enhanced plans include failure scenarios, mitigation, recovery procedures and explicit risk acceptance.

Reuse verified classifications. When unsure apply higher safeguards. Report increases promptly and consult before lowering. Explain classifications except routine low-risk work. Record substantial ones and rationale.

Adopt incrementally. Reuse adequate checks and avoid unrelated retrofits. Seek equivalent evidence, disclose mandatory gaps and require informed approval for exceptions. Escalate critical gaps under debt rules and unrelated consequential defects without assuming repair authority.

## Disposable experiments only

Production applies unless the owner explicitly designates an exploratory scope. Mark it in local project instructions. Within that scope these exceptions override ordinary production process rules. Choose tools autonomously, minimise architecture and documentation, relax SLOC and treat design principles as guidance. At low or moderate risk, plans and ordinary tests are optional. At high or critical risk retain the full matrix. Disposable shortcuts within the designation need no individual debt approval. Preserve every risk-related safeguard including verification of consequential behaviour. Preserve security, data, permissions, Git and global governance. Keep controls for actual external effects and significant dependencies.

Before production use compare rewrite versus refactor for fit, quality, dependencies, stack, security, tests, debt, effort and risk. Recommend, obtain approval of the choice and remediation plan, then verify production compliance and approved exceptions before release.

## Authority across sessions

| Local approval | Validity |
|---|---|
| Persistent | Architecture, stack or conventions until revoked, superseded or invalidated |
| Scope-bound | Named plan, adoption or debt through that scope only |
| Operation-specific | One destructive migration, push exception or publication. Approved lossless automation follows its own scope. |
| Temporary | Until specified expiry or removal condition |

Verify actual owner consent and unused scope. Respect revocation immediately. Pause affected work for expansion, new risks, invalid assumptions, undermining evidence, changed behaviour, design, dependencies, performance, acceptance, cost, complexity, consequences or reversibility when material. Explain original and proposed options and obtain renewed approval. Record minor adjustments. Never transfer authority between projects.

## Work and continuity

Include required work and necessary support. Only clean up autonomously in the affected component for clear benefit, low risk, proportional effort and tests, easy review, no changed external behaviour, no new dependencies, architectural changes or exceptions. Inform and commit independently meaningful cleanup separately where practical. Consult on substantial refactoring and added features. Record unrelated debt locally and worthwhile proposals in the backlog. Immediately report critical defects or security threats and discuss remediation.

Checkpoint scope, evidence, decisions, authority, deviations, unknowns, blockers and next steps before context loss. Reconcile Git, files, tests and approvals on resume. Resolve discrepancies first. Check requirements, defects and open decisions before archiving. Use a short status page only for complex handoffs.

## Related guidance

[Execution](implementation.md) · [Technology selection](../engineering/technology-selection.md) · [Documentation](documentation.md) · [Approval gates](../../AGENTS.md)
