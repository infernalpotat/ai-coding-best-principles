# Release and publication

## When to recommend preparation

Assess readiness at approved milestones and after significant features, accumulated improvements, breaking changes or candidate verification. Explain user benefit, risks, version and next stage. Expedite critical fixes and coordinate sensitive disclosures. Internal work alone seldom warrants release. Avoid commit or time quotas. Honour approved local schedules and revisit a declined proposal only on material change or request.

## Version decision

Use Semantic Versioning for every project. Evaluate cumulative impact since the relevant previous release independently of commit labels. Include established behaviour, APIs, CLI options and exit codes, defaults, formats, protocols, plugins, automation and supported environments.

| Impact | Stable increment |
|---|---|
| Compatible defect, security or performance correction | Patch |
| Compatible feature, optional setting or deprecation | Minor |
| Removed or incompatible guarantee, including dropped platform support | Major |
| Internal, test or documentation work alone | None independently, unless the content is a product or contract. Classify its actual effect. |

Use the highest applicable increment. During 0.y.z development prefer 0.1.0 initially, patch for compatible fixes and the next minor for features or breaks. Describe incompatibilities and preserve approval and data protections at every version. Use alpha, beta or rc identifiers for evaluation, broader testing or a release candidate as appropriate. Obtain explicit approval before declaring 1.0.0 stable.

Maintain one authoritative application version. Derive metadata where practical and verify packages, binaries and tags agree. Version APIs, configuration and storage schemas independently when their compatibility cycles differ.

## Support and preparation

Default to current production. Honour existing commitments until approved expiry or explicitly authorised retirement. Obtain approval for additional supported lines and record scope and duration locally. For unsupported versions recommend an upgrade or seek a support exception.

Begin preparation only after explicit approval. Limit changes to version metadata, stabilisation, notes, builds and verification within scope. Apply [Git roles and safeguards](git.md) including branch, push and tag permissions. Confirm exact baseline, destination, protections and publication or deployment triggers before acting. Use approved mappings for main and develop. Open or update a [release PR](pull-requests.md) to the applicable target for separate merges where supported and authorised.

| Situation | Verified source and destination |
|---|---|
| Ordinary production | Select a production-ready revision of develop for main. Never assume the tip qualifies. |
| Continued development or extended stabilisation | Isolate on `release/<version>` from the verified baseline into the intended release target. |
| Urgent production correction | Start `hotfix/<description>` from affected production for main. Exclude unfinished development. |
| Older supported line | Use an approved maintenance target, created on demand from the verified historical release or another explicitly approved baseline. Prefer `maintenance/<major>.x` or `maintenance/<major>.<minor>`. Route `fix/<line>/<description>` or urgent `hotfix/<line>/<description>` from the affected baseline to that line. |
| Approved single integration branch | Verify and tag the exact approved integrated revision. Skip a redundant merge. Preserve all release and trigger gates. |

Assess every correction across development and all supported lines, including stabilisation and hotfix changes. Investigate uncertainty. Verify and record existing protection where already fixed. Transfer or adapt only applicable corrections. Never merge an entire historical line solely to transfer a fix. Consult before breaking compatibility. Obtain separate integration authority and independently review and verify each affected line, including develop.

## Candidate evidence

For production releases maintain proportionate local [release verification](../../templates/RELEASE_VERIFICATION.md) evidence. Reuse an existing equivalent, including a concise section in a small project. Update it through reconciliation. Keep sensitive material restricted.

- Compare scope to acceptance criteria and production eligibility. Run [Full and relevant Extended checks](../quality/verification.md). Review findings, reassess debt, audit documentation, diagnostics, dependencies, licences and security. Generate required software bills of materials.
- Verify applicable platforms, performance budgets, compatibility, packaging, clean install, upgrade, migrations, preservation and recovery on isolated targets. Test the actual distributable.
- Prefer reproducible, controlled builds with lockfiles. Record source revision, environment, build steps and artifact identities. Inspect contents for unintended files and secrets. Generate checksums for distribution. Use approved signing infrastructure. Never create signing identities or expand access independently.
- Prepare [release notes](../../templates/RELEASE_NOTES.md) from verified Git history, actual changes and local records. Explain user consequences and required actions. Omit irrelevant or sensitive details. Keep history in Git without a separate changelog.

Keep [narrow corrective interventions](../engineering/security.md) separate from ordinary delivery. Never treat partial containment as release clearance. Block on failed mandatory checks, critical defects, unacceptable security or integrity risks, missing approvals, unapproved debt, unverified consequential migrations, version mismatch, untraceable artifacts or unresolved automation effects. Disclose other limitations for assessment and required acceptance.

## Release identity and approvals

Trace each distributed file to its actual inputs. Record reviewed, verified, integrated, tagged and build revisions separately, plus artifact identity by checksum. Identical trees can yield different archives when commit metadata changes.

1. Present candidate and target revisions, checks, limitations, risks, recovery, build strategy and tag. Obtain fresh release approval for integration and annotated tagging. Apply Git safeguards including renewed review and approval for every changed source revision.
2. Verify the exact approved single-branch revision or integrate into the approved production or maintenance target by fast-forward or ancestry-preserving merge. Never squash release history. Confirm ancestry, integrated revision and contents against the approved outcome.
3. Establish the final files using the table below. On unexpected divergence suspend tagging and publication, preserve recovery evidence, investigate and repeat affected checks. Renew approval for material changes to sources, products, consequences or risks. Never silently substitute a rebuild.
4. Apply and verify the annotated v-prefixed version tag against the approved final commit. If building requires the tag, justify the sequence change and enforce verification before distribution.
5. Publication requires separate explicit approval for each intended destination, including hosted releases, packages and binaries. Obtain it **before the trigger**, even a merge, tag or push. Deployment requires its own approval. If automation cannot prevent premature distribution, withhold the trigger and propose a safe alternative. Credentials grant no authority.
6. Confirm published version, files and checksums at each destination. Report integration, tag, publication and deployment separately. Reconcile fixes across affected lines.

| Decision | Evidence required |
|---|---|
| Build | Prefer the final release revision for revision-sensitive archives, executables and images. Check embedded identity and revision-specific links. |
| Promote unchanged files | Prove equivalence of approved source, dependency versions and integrity, toolchain, settings, generated inputs, metadata, behaviour, packaging and applicable security and licence evidence. Record the real build revision. If uncertain rebuild and verify or hold. |
| Verify final distribution | Test actual packages including layout, permissions, versions, installation, upgrades, compatibility, preservation and recovery as applicable. Verify checksums and applicable signatures against final bytes. Match the software bill of materials to the product, build revision and dependencies. |
| Rebuild or change inputs | Invalidate affected evidence. Explain differences, repeat affected checks and refresh checksums, signatures and inventories as needed before distribution. |

## Failure and recovery

| Failure | Response |
|---|---|
| Preparation or verification fails | Hold release, correct within scope, repeat affected checks and reassess approval. |
| Integration succeeds but tagging fails | Inspect actual branch and tag state. Resume safely without repeating integration. |
| Tag exists, upload failed or partial publication | Verify tag, artifact identities and each destination before retrying only missing authorised steps. |
| Published defect or wrong tag | Assess impact and consult. Never silently move a published tag, replace contents or withdraw a release. Never reuse a distributed version for different content. Changed contents require a new version. Restore only verified identical files under explicit authority. |
| Data loss risk or incompatible rollback | Escalate immediately, recommend containment, preserve originals and establish a safe recovery path before acting. |

## Related guidance

[Dependencies](../engineering/dependencies.md) · [Security and privacy](../engineering/security.md) · [Approval gates](../../AGENTS.md)
