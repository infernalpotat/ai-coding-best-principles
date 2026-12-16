# Library governance

The owner approved initial authoring of this library, including all six decisions in [PLAN-0001](plans/PLAN-0001.md). The source of truth is this repository. Its global subtree is the deployment payload. Local records and samples instantiated from templates remain in their own projects.

## Change procedure

1. Identify the problem, evidence, alternatives, effect on existing permissions, projects and agent context, and proposed change. Keep private examples local.
2. Obtain explicit approval before adding, revising, moving or retiring global rules, profiles or templates. Record authority and scope locally. A feature task cannot grant this authority. Do not let a proposed text authorise its own adoption.
3. Change the authoritative rule, cross-references, [index](REQUIREMENTS.md), applicable behavioural cases and validation together. Keep approval boundaries in the global entry point. Check contradictions, fallback behaviour, link targets, completion rules and context cost.
4. Use SemVer in VERSION. Clarifications are patch candidates, compatible additions minor, and incompatible changes to permissions, discovery or required workflows major. Preserve old releases and history in Git. A version bump is subject to release preparation approval.
5. Verify in an isolated home, get independent review when supported and authorised, and request approval for the exact reviewed change. Apply the project's Git policy. Global installation, update, rollback or development linking requires a distinct, explicit decision for the target, version, mode and effects. Live linking also requires approval for changes that would immediately become live.

## Boundaries

No secret, personal identifier, private code sample or project-specific approval belongs in the distributable directory. Use placeholders and sanitised examples. Keep installation records and local exceptions outside the library. Use Git for history. Never assume a completed plan, an installed copy, an automated check or an earlier approval authorises release.
