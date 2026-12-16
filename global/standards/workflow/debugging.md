# Investigate defects

## Establish the cause

1. Preserve evidence and user data. Compare expected and observed behaviour against authoritative contracts. Record versions and conditions. Create a minimal reproduction or failing regression test with synthetic inputs where practical. If unreproduced, compare environments and gather evidence.
2. Inspect authorised logs and recent changes. Separate confirmed causes, probable explanations, hypotheses and unknowns. Rank competing explanations by evidence. Vary one significant factor at a time where possible.
3. Require evidence before corrective production edits. Isolate experiments. Before trying an unrelated hypothesis, isolate or safely undo only your own failed edits. Protect unrelated work.
4. Make the smallest complete correction. Confirm the cause before declaring a non-trivial defect resolved. Repeat the original reproduction and related regressions. Check similar components proportionately and investigate why consequential defects escaped verification. Remove temporary instrumentation.

## Count failed corrections per defect

Count each proposed fix, replacement fix or compensating behaviour change that fails verification. Exclude reading, research, logs, instrumentation, reproductions and diagnostic probes testing a hypothesis without attempting a fix. Preserve the cumulative count across sessions and reassessments.

| Trigger | Required action |
|---|---|
| Each failure | Inspect results and update the hypothesis. |
| Three failed correction attempts | Stop speculative edits. Reassess assumptions, failed hypotheses, missing evidence and strategy before another fix. |
| Six failed corrections | Record the count, result and next decision locally, then consult the owner. Until authorised, limit this defect to safe read-only investigation. Continue independent authorised work. |
| Repetition, stalling, added risk or scope growth | Escalate earlier with evidence and options. Consult before architectural restructuring. |
| Intermittent or environment-dependent | Preserve seeds and conditions. Seek alternative evidence and disclose gaps. |
| Workaround or symptom relief only | Disclose uncertainty and trade-offs. Keep the investigation open. Obtain applicable debt approval before containment. |

For complex, unresolved or multi-session work maintain a local [investigation](../../templates/INVESTIGATION.md) with significant failed hypotheses, results, attempt count, decisions, blockers and next action. Never mask defects with arbitrary delays, excessive retries, fallback values, broad suppression or weaker assertions.

## Related guidance

[Testing](../quality/testing.md) · [Technical debt](../quality/technical-debt.md) · [Failure and recovery](../engineering/error-handling.md) · [Approval gates](../../AGENTS.md)
