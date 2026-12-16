# ADR-0001 · Separate source, deployment and local records

Accepted 2026-12-15 under [PLAN-0001](../plans/PLAN-0001.md).

## Context and decision

Users need consistent approvals across projects and detailed guidance only when relevant. Store the governing guide, standards and templates under global/. Keep tooling, tests and this project's own AGENTS.md outside the distributable tree. Use a standard-library Python toolchain and Markdown. Target Linux. Store versioned copies and switch an active reference on explicit deployment. Offer development linking separately. Support rollback to retained versions.

## Alternatives and consequences

A single instruction file consumes context on every task. Copied project libraries drift. A direct global link to the checkout would publish incomplete edits. Modular documents need verified routing and an explicit read step. Versioned deployment introduces storage and pointer validation in exchange for reversible upgrades.

Bash is convenient for small commands but makes structured validation and isolated filesystem tests awkward. Rust offers strong types and native binaries at the cost of build dependencies and compilation. Python supports both jobs without third-party runtime packages. Revisit if an approved distribution target lacks a suitable interpreter or symlinks.
