# Tests as behavioural evidence

Apply before implementation, changes to tests, bug fixes and refactoring. Default to red, green, refactor. Specify the behaviour independently, show the expected failure, make it pass, improve and rerun. Explain genuine exceptions and preserve alternative verification. Prioritise bug reproduction, critical rules, data integrity and failures.

## Choose the level

| Question | Technique |
|---|---|
| Does a rule hold? | Focused examples, bounds, negative cases and property-based checks where suitable. |
| Are calculations correct? | Independent references, precision criteria and invariants. |
| Can implementations substitute? | Shared contract suite required for consequential interchangeable implementations, including relevant doubles. |
| Does data survive failure? | Isolated integration, fault simulation, historical fixtures and recovery tests. |
| Can a user finish? | Scenario acceptance, end-to-end flows and visual or interaction checks. |
| Will a refactor preserve behaviour? | Characterise observable behaviour first. Flag suspected existing defects separately. |

Prefer real internal components, temporary files and isolated matching databases. Control clocks and randomness. Use justified boundary doubles for safety, determinism, cost or fault injection. Verify fidelity through contracts or real integration. No destructive use of production resources. Avoid assertions about incidental call order.

## Organisation

Co-locate unit tests where idiomatic. Group broader tests, fixtures and support by workflow or subsystem. Name behaviour, conditions and expected outcome. Arrange, act and assert one coherent scenario. Prefer DAMP readability over deduplicating simple assertions. Extract repeated setup and parameterise common cases without hiding expected values. Preserve independent test literals.

Isolate mutable state, support independent and parallel execution where applicable, clean up owned resources and retain failing seeds. Prefer deterministic synchronisation over arbitrary sleeps.

## Review thresholds

Measure test SLOC independently including inline tests. Exclude comments and blanks. Classify specialised fixtures with explanation. Prefer 1–200, accept 201–300, review grouping at 301–500, investigate decomposition at 501–800 and justify consolidation at 801–1,199. Consult at 1,200 and require organisational review and approval at 2,000. Apply [growth rules](../engineering/coding-principles.md) to creation, crossings and expansion, including new responsibilities, significant behaviour and cumulative growth of 10% or 200 test SLOC, whichever comes first. Preserve readable scenarios.

## Test integrity

Derive expected results independently wherever practical. Reproduce defects first where feasible. Review test edits independently of production changes. Explain consequential expectation changes. Difficulty passing never justifies weakening assertions.

| Finding | Mandatory response |
|---|---|
| Valid test fails | Fix the implementation. For unrelated defects preserve evidence and report. |
| Test contradicts an established contract or approved behaviour change | Correct it against that independent authority and document the difference. Investigate ambiguity and consult if unresolved. |
| Snapshot diff | Inspect and justify each meaningful change against independent evidence before accepting. Never blindly refresh. |
| Intermittent failure | Rerun to investigate. Preserve conditions and seeds. A passing rerun alone cannot establish resolution. |
| Proposed suppression | Never silently skip, disable or suppress failures. Obtain approval before disabling. Temporary quarantine requires approval, local debt tracking, remediation and reassessment conditions. |
| Obsolete or redundant coverage | Verify obsolescence and disclose retirement after approved behaviour removal. Consolidate only with equivalent protection. Always obtain approval before losing critical regression coverage. |

Keep durable regression protection and explain non-obvious cases. Check that critical tests detect representative faults where practical, using mutation testing when useful.

## Related guidance

[Verification](verification.md) · [Investigation](../workflow/debugging.md) · [Self-review and completion](code-review.md) · [Approval gates](../../AGENTS.md)
