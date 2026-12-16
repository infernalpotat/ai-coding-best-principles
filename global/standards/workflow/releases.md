# Release and publication

Require Semantic Versioning for every project. Use an authoritative version definition and verify package metadata, binary version and tag consistency. Keep configuration schema versions separate.

## Decisions

| Change to supported contract | Proposed version |
|---|---|
| Compatible correction or performance repair | Patch |
| Compatible feature or deprecation | Minor |
| Incompatible change after stability | Major |
| Internal, test or documentation-only change | No independent increment required |

During initial development use 0.y.z with explicit compatibility notes. Use alpha, beta or rc prerelease identifiers as appropriate. Never infer permission to lose data from an early version. Evaluate actual impact independently of commit labels.

## Procedure

1. Begin only after release preparation authorisation. Propose a version, prepare evidence, notes and the release PR within remote permissions. A temporary release branch is optional for stabilisation. Reconcile urgent main fixes into develop.
2. Verify release builds, supported environments, packaging, install and upgrade, rollback, data migration, open risks, diagnostics, dependencies and licences. Produce SBOMs where required. Resolve critical security risks or obtain explicit acceptance. Audit local documentation and approvals.
3. Summarise features, fixes, migration, compatibility issues and known limitations from Git and local records. Keep history in Git.
4. Check automation before tagging. Obtain fresh approval for the actual reviewed candidate. Preserve ancestry into main using an appropriate merge or fast-forward. Release approval covers this integration and annotated v-prefixed version tag. Never silently move a published tag.
5. Publication requires separate explicit approval, including before any merge, tag or push that triggers it. Remote operations retain their permission gates. Verify actual results and report separately.

## Related guidance

[Git](git.md) · [Pull requests](pull-requests.md) · [Security and privacy](../engineering/security.md) · [Approval gates](../../AGENTS.md)
