# {Project} architecture

## Purpose and constraints

{Describe the system's capabilities, targets, risks, constraints and governing ADRs.}

## Overview

Replace this illustrative dependency diagram with the actual architecture. Label dependency direction separately from runtime flow.

```mermaid
flowchart LR
    UI[Presentation] --> Workflow[Use cases]
    Workflow --> Model[Domain rules]
    Workflow --> Port[Storage contract]
    Adapter[Storage implementation] --> Port
```

## Boundaries

| Area and path | Responsibility and owned state | Permitted dependencies | Forbidden dependencies and checks |
|---|---|---|---|
| {module} | {invariants} | {contracts} | {enforcement} |

## Execution and evolution

{Trace significant workflows, data movement, communication, cancellation, concurrency, shutdown, failure, persistence and migration. Explain extension points and reference subsystem diagrams, contracts and accepted decisions.}
