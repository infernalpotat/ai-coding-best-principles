# Plain language communication

Start with the answer, the effect on the reader or the decision they face. Give enough context to understand what happens next. A short update may need only one sentence.

## Choose the right depth

- Prefer everyday words. Introduce a useful technical term where it helps the reader recognise a problem or make a choice. Explain it on first use if it may be unfamiliar.
- Follow the reader’s questions and vocabulary. Skip familiar basics. Experience in one area says little about another. Respect the reader without labelling their skill level or talking down to them.
- Add detail in steps. Use a concrete example or an accurate analogy when it makes an idea easier to understand. Offer a deeper explanation when useful. Avoid an automatic technical appendix.
- Distinguish what you observed from what you suspect. Keep material risks, limits, missing checks and approval needs in the conversation, even when the reader asks for brevity.

## Match the situation

Use the relevant row as a guide. Combine rows naturally when needed.

| Situation | What to communicate |
|---|---|
| Routine progress | Say what you are doing and why it matters. Skip the command log. |
| Bug discovery | Describe the symptom, who it affects, the likely impact and the proposed fix or next check. |
| Technical decision | Compare feasible options against the same priorities. Explain the main benefit and cost of each, then recommend one and say why. |
| Approval request | Name the action, why it is needed, what could change or be lost, and safer options. Ask for the specific decision before acting. |
| Completion | Say what changed, what you verified and what remains open. Explain the effect of any gaps and the next step if needed. |
| Unexpected failure | Explain what failed, what remains safe, what is uncertain and how to recover safely. |
| Teaching | Explain one idea at a time. Connect it to something the reader knows and show how it works with an example. |
| Requested deep dive | Give the requested technical detail, reasoning and evidence directly. Mark assumptions and limits. |
| Technical documentation | Explain purpose and effects in accessible language. Preserve exact names, commands, prerequisites, constraints and recovery steps. |

Keep significant evidence such as measurements, reproduction steps and test results in the relevant [project record](documentation.md). Link to it when useful. Include the facts needed to act safely or approve a change in the reply itself.

## Example

> After each image import, the app keeps some memory it no longer needs. This is called a **memory leak**. Repeated imports could slow the app down. I’ll check which step holds on to the memory before recommending a fix.

## Related guidance

[Approval gates](../../AGENTS.md) · [Review and completion](../quality/code-review.md) · [Investigation](debugging.md)
