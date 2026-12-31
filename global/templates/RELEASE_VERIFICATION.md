# Release verification · {product and version}

{Local evidence for the release team. Reuse existing records, link supporting evidence and omit irrelevant sections. Keep sensitive details restricted. Record unknowns and pending actions explicitly.}

## Scope

{Release type, supported line and term, intended users, changes, acceptance criteria, compatibility limits, target platforms and link to user-facing release notes.}

## Decisions and permissions

| Action | Decision, owner and date | Scope, limits and evidence |
|---|---|---|
| {preparation, integration, tag, push, publication or deployment} | {approved, pending, withdrawn or expired} | {candidate, target, method, triggers, conditions and reference} |

{Record each decision separately. Identify automatic effects and how distribution is held until verification and authority are confirmed.}

## Source and build history

| Stage | Exact identity | Evidence |
|---|---|---|
| Reviewed | {source branch and commit, target and base} | {review, approved outcome and risks} |
| Verified | {tested commit and tree} | {checks and any evidence reused} |
| Integrated | {destination, final commit and tree} | {ancestry, comparison and deviations} |
| Tagged | {annotated tag and resolved commit} | {identity check and remote status} |
| Built | {actual source commit per build} | {build steps, environment, tools, inputs and configuration} |

{Explain differences and justify promotion or rebuild. Record dependency versions and integrity, generated inputs, embedded metadata and reproducibility limits.}

## Artifact inventory

| File and platform | Build reference | Final checksum | Integrity evidence |
|---|---|---|---|
| {filename or package ID} | {build and source} | {algorithm and value} | {verification, signature where applicable and software bill of materials} |

## Verification and compatibility

{Full and Extended checks, actual package contents and permissions, security and licensing, supported environments, installation, upgrades, interfaces and migrations. Identify fresh and reused results, failures, limits and evidence repeated after changes.}

## Recovery

{Preserved originals, recovery source, rollback compatibility, rehearsal and result. Record partial failures, containment, remaining risks and any separate recovery authority.}

## Publication and reconciliation

| Destination | Intended artifact and permission | Observed result | Next action |
|---|---|---|---|
| {channel} | {release, checksum and authority} | {actual version, identity check and status} | {remaining checks or recovery} |

{Distinguish distribution from deployment. Track each applicable correction across development and supported lines, separate approval and verification evidence, blockers and follow-up owners.}
