# Verification strategy

Run from the repository root. Nonzero exit means investigate the reported failure. No command here activates global instructions.

| Mode | Command | Evidence |
|---|---|---|
| Quick | `python3 -B scripts/verify.py --quick` | Syntax, common credential markers, inventory, table columns, Markdown conventions, links to approval rules, context bytes, rule classes, approval phrases, trace IDs and decision anchors |
| Standard | `python3 -B scripts/verify.py` | Quick checks plus isolated unit and integration tests with warnings treated as errors |
| Full | `python3 -B scripts/verify.py --full` | Standard checks with coverage.py, branch measurement and independent gates for deployment modules |

For full mode use a separate interpreter with coverage.py (verified with 7.18.0). The optional tool is test-only and absent from the payload. Use an authorised disposable environment. If unavailable the full command fails. Standard checks still run independently. Outputs go to terminal and temporary coverage files. No live home is read as a test fixture.

With Git available, Standard and Full also exercise the root `.gitignore` in a disposable repository. Confirm that release outputs under `/dist/` are ignored while nested source directories and archive fixtures stay visible. Without Git this case reports a skip.

## From commands to decisions

| Obligation | Method and responsibility | Evidence |
|---|---|---|
| Focused · changed rule or helper | Author runs selected unit tests or checks affected situations against the rule | Failing case, correction and result |
| Quick · checkpoint | Author runs Quick above | Structural counts and diagnostics. Tests deliberately excluded. |
| Standard · commit | Author uses the single Standard entry above and reviews the staged diff, tests, documentation and sensitive content | Counts, warnings, skips, scope and review findings |
| Full · phase or readiness | Author runs Full and reviews applicable contracts, architecture, security and decision cases. Independent reviewer assesses substantial changes and PRs where supported and authorised. | Per-module results, reading deltas, findings, gaps and candidate revision |
| Extended · release or critical changes | Author adds applicable isolated recovery, interruption, contention and platform checks | Environment, procedure and observed outcomes in the plan or release record |

The local runner checks structure, executes selected suites and enforces measured floors in Full. It cannot judge decisions or grant readiness. Check test counts and skips even on exit zero. Investigate missing Git coverage when applicable. No remote result is assumed. Reconcile methods with the [verification standard](../global/standards/quality/verification.md) when tooling changes. Record fresh, reused or alternative evidence, unresolved obligations and any scoped approvals separately. Human integration approval remains independent.

## Risk and evidence

| Requirement | Evidence to inspect |
|---|---|
| Deployment integrity | At least 95% lines and 90% branches individually for bundle, deploy, install, update and rollback. All five currently contain both statements and branches. Reject empty, inconsistent or missing counts and investigate changed eligibility before revising expectations. Test real commands in disposable homes, including spaces, tamper, existing files, broken links, interrupted activation, reactivation and rejection of invalid versions. |
| Release records | Check distinct destinations for user notes and local verification. Compare the installed verification template byte for byte with the approved source in a disposable home. |
| Register fidelity | Independently count IDs, check owners and decision gates. Inspect each scenario's intended response against its owner and central instructions. |
| Credential hygiene | Offline marker check for common keys and assignments, plus manual staged review. Use an approved dedicated scanner where available. Markers are limited. |
| Review and deployment | Compare complete diff, assess context footprint, review consent and document limitations. Verify discovery after a separately authorised installation. |

## Behavioural review

The file `tests/scenarios/decisions.json` contains situations, expected decisions, requirement IDs and short evidence anchors. During review, reason from the situation and available instructions before comparing against the expected decision. Check authorisation, scope, preservation and escalation. Explain mismatches and correct authoritative guidance under approval. Future runtime evaluations should use isolated, authorised sessions with synthetic data and no external effects.

Automated checks verify presence and linkage. They cannot establish agent compliance, external link availability, working tree precedence or diagram rendering. Coverage measures executed paths, not the quality of decisions. Keep expected outcomes independent of implementation. No user data or network required.
