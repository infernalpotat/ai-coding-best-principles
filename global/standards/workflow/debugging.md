# Investigate defects

Use for defects, unexplained behaviour, failing checks or persistent regressions. Preserve initial evidence and protect affected user data.

## Investigation loop

1. Establish expected behaviour from authoritative contracts. Record versions, conditions and safe reproduction with synthetic inputs.
2. Inspect logs, recent changes and transitions. Label confirmed observations, probable explanations, hypotheses and unknowns distinctly.
3. Form competing explanations. Vary one condition at a time where possible. Instrument only as needed and retain useful diagnostics safely.
4. Confirm the underlying mechanism before declaring a non-trivial defect resolved. Check related implementations, establish a failing regression case and correct the cause.
5. Repeat the original reproduction and adjacent cases. Review regressions, remove temporary instrumentation, reconcile records and disclose remaining limits.

## Escalation

| Situation | Required action |
|---|---|
| Three failed correction attempts on the same defect | Stop speculative edits. Reassess assumptions, unsuccessful hypotheses and missing evidence. Restore isolated failed experiments and change strategy. Investigative probes are distinct from correction attempts. |
| Intermittent failure | Preserve conditions, seeds and observations. Improve instrumentation without arbitrary sleeps. |
| Unavailable hardware or services | Seek alternate evidence and disclose what remains unverified. |
| Workaround only | Explain containment, outstanding cause and trade-offs. Obtain approval and track debt. |
| External blocker | Report what was attempted, risk, remaining decision and independent progress. |

For complex, unresolved or multi-session problems maintain a local [investigation](../../templates/INVESTIGATION.md). Do not mask a defect with fallback values, broad catches or repeated reruns. Reopen decisions only when evidence warrants it.

## Related guidance

[Testing](../quality/testing.md) · [Technical debt](../quality/technical-debt.md) · [Failure and recovery](../engineering/error-handling.md) · [Approval gates](../../AGENTS.md)
