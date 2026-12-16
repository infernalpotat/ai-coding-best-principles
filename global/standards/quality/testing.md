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

Isolate mutable state, support independent and parallel execution where applicable, clean up owned resources and retain failing seeds. Avoid sleep-based synchronisation. Investigate flakes. Never weaken tests or update snapshots merely to match output.

## Review thresholds

Measure test SLOC independently including inline tests. Exclude comments and blanks. Classify specialised fixtures with explanation. Prefer 1–200, accept 201–300, review grouping at 301–500, investigate decomposition at 501–800 and justify consolidation at 801–1,199. Consult at 1,200 and require organisational review and approval at 2,000. Apply [growth rules](../engineering/coding-principles.md) to creation, crossings and substantial or cumulative expansion. Preserve readable scenarios.

## Regression safeguards

Reproduce failures first where feasible. Keep a durable safeguard and the rationale of non-obvious cases. Consolidate only with equivalent coverage. Disclose justified retirement after approved behaviour removal. Always seek approval before losing critical coverage. Measure assertions with mutation testing where practical. Check that cases detect representative faults.

## Related guidance

[Verification](verification.md) · [Investigation](../workflow/debugging.md) · [Self-review and completion](code-review.md) · [Approval gates](../../AGENTS.md)
