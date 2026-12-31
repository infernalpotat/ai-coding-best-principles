# Investigate defects

## Establish the cause

1. Preserve evidence and user data. Compare expected and observed behaviour against authoritative contracts. Record versions and conditions. Create a minimal reproduction or failing regression test with synthetic inputs where practical. If unreproduced, compare environments and gather evidence.
2. Inspect authorised logs and recent changes. Separate confirmed causes, probable explanations, hypotheses and unknowns. Rank competing explanations by evidence. Vary one significant factor at a time where possible.
3. Require evidence before corrective production edits. Isolate experiments. Before trying an unrelated hypothesis, isolate or safely undo only your own failed edits. Protect unrelated work.
4. Make the smallest complete correction. Confirm the cause before declaring a non-trivial defect resolved. Repeat the original reproduction and related regressions. Check similar components proportionately and investigate why consequential defects escaped verification. Remove temporary instrumentation.

## Count failed corrections per defect

Track one cumulative history per defect across agents, sessions, branches, renames, new hypotheses and reverts. Separate defects only on evidence of independent problems. Before corrective work reconcile missing or conflicting records and verify remaining authority.

| Purpose | Accounting |
|---|---|
| Reading, research, logs, instrumentation, reproduction tests and diagnostic probes | No attempt unless trying a correction. Judge intent even when labelled diagnostic. |
| Fix, replacement, test repair, workaround or corrective rollback | Count each unsuccessful solution once, including regressions. Coordinated edits form one solution. |
| Undoing failed work or repeating unchanged checks | No additional attempt. Preserve prior failures. |
| Interrupted check or unrelated environment failure | Keep pending verification distinct from confirmed failure. Resolve it before replacing the solution or consult if blocked, even with starts left. |

| Trigger | Required action |
|---|---|
| Each failure | Inspect results. Repeat only with material new evidence, understanding or strategy. |
| Three failed correction attempts | Stop speculative edits. Reassess assumptions, failed hypotheses, missing evidence and strategy before another fix. |
| Six failed corrections | Record the count, result and next decision locally, then consult the owner. Until authorised, limit this defect to safe read-only investigation. Continue independent authorised work. |
| Repetition, stalling, added risk or scope growth | Escalate earlier with evidence and options. Consult before architectural restructuring. |
| Intermittent or environment-dependent | Preserve seeds and conditions. Seek alternative evidence and disclose gaps. |
| Workaround or symptom relief only | Disclose uncertainty and trade-offs. Keep the investigation open. Obtain applicable debt approval before containment. |

After six failures require explicit approval for a bounded strategy. Default to at most three additional attempts per approved continuation unless an alternative bound is agreed. Charge each start immediately, separately from confirmed failures. Stop corrections at the first limit, invalid strategy, increased risk, lost authority or stalled progress. Reassess and consult again. Finish only still-authorised outstanding verification when starts are exhausted. Never reset totals.

For complex, unresolved or multi-session work maintain a local [investigation](../../templates/INVESTIGATION.md) with significant failed hypotheses, results, attempt count, decisions, blockers and next action. Track Investigating, Correcting, Verifying, Reassessment required, Awaiting owner decision, Blocked, Mitigated or Resolved as appropriate. Require verified correction and regression protection for resolution. Never mask defects with arbitrary delays, excessive retries, fallback values, broad suppression or weaker assertions.

## Related guidance

[Testing](../quality/testing.md) · [Technical debt](../quality/technical-debt.md) · [Failure and recovery](../engineering/error-handling.md) · [Approval gates](../../AGENTS.md)
