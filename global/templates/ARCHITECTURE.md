# {Project} architecture

## Purpose and constraints

{Describe the system's capabilities, targets, risks, constraints and governing ADRs.}

## Overview

{Cover applicable system context, components, dependencies, runtime, data, state and deployment views. Combine where clear. Distinguish proposed designs and link ADRs.}

Replace this dependency example with the implemented structure. Label dependency direction, runtime communication and data flow separately.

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
