# ADR-0002 · Licence the standards and software separately

Strategy accepted by the project owner on 2026-12-17. The wording of the additional permissions is pending review.

## Decision

The [licence map](../../LICENSE) assigns [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) to the written material and [MIT](https://opensource.org/license/mit) to the tooling and tests. Keep the [CC legal text](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.txt) intact. Publish [additional permissions](../../LICENSES/ADDITIONAL-PERMISSIONS.md) separately as described in the [Creative Commons FAQ](https://creativecommons.org/faq/).

## Rationale and trade-offs

The owner wants commercial developers to use the standards and pay for expertise while keeping the standards themselves free to obtain. BY-SA alone permits resale. BY-NC-SA alone leaves uncertainty about commercial development and paid services. Separate permissions address those uses and let teams license completed project documents independently. A custom licence could prescribe terms for every adaptation but would increase adoption and maintenance costs.

ShareAlike does not automatically extend the extra permissions to another author's changes. Check contributions to this repository for the same permissions. Users of external forks must check what the fork's authors grant. Revisit the decision if this distinction prevents adoption.

## Distribution and checks

Keep the root LICENSE and LICENSES directory together in source archives. Verify them against the reviewed tree and run the standard checks from the extracted archive. The installed Markdown snapshot remains limited to the [approved payload](0001-bundle.md). Keep the source notices available when redistributing it.

Apply the notices to revisions carrying this decision. The existing v0.1.0 tag and its prepared archive are unchanged. Any separate grant for earlier revisions requires an explicit decision.
