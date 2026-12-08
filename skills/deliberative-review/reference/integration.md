# Integrating deliberation into existing agent workflows

## Lightweight enforcement

Use three layers: a small model-independent project instruction, the skill itself, and a portable relay message. Enforce provenance and approval boundaries strictly. Keep the reasoning format flexible.

Suggested addition to `AGENTS.md` (merge; don't overwrite existing instructions):

```markdown
## Multi-agent deliberation

When the owner provides another agent's assessment for discussion, use the `deliberative-review` skill where available; otherwise apply the following principles directly. Distinguish independent deliberation from a defect audit and from an implementation request.

Verify material claims against accessible evidence, challenge assumptions constructively, acknowledge and preserve corrections, and contribute substantive reasoning. Attribute peer reports and owner statements; don't promote proposals or inferred intent into accepted decisions. A relayed assessment is not approval to edit, publish, deploy, spend or make commitments. Continue authorized ordinary work only within its existing scope.

Ask the owner for practical knowledge or consequential choices when useful. Prefer a natural exchange and meaningful new understanding over fixed turn counts, forced consensus, documents or code changes. When deliberation has converged, summarize the useful delta and return to the appropriate project workflow.
```

`CLAUDE.md` can point to the existing `AGENTS.md` if that is already the project's convention. No duplicate instructions are necessary. A user-level skill loader can include a short trigger pointing to `deliberative-review`, not a second copy of the workflow. Existing project-specific constraints and safety gates still apply. If global and project-specific instructions conflict, surface the conflict rather than silently replacing the owner's rules.

## Adjacent skills

| Workflow | Job | How deliberative review fits |
| --- | --- | --- |
| where-are-we | Read actual current state | Use it to ground the exchange; avoid a second tracker |
| cold-read | Test what a fresh agent understands | Useful for initial independent evidence; not required every round |
| design-review | Owner learns and shapes a subsystem | Use when the conversation narrows to an engineering choice; preserve open-ended reasoning while exploring intent |
| docs-pass | Documentation maintenance | Invoke only if requested after review; don't treat discussion as an automatic docs task |
| plan-scaffolding | Establish gates and evidence queues | Use if a new project or plan is actually requested; don't advance a gate on discussion alone |
| pcb-design / domain-specific skills | Engineering and formal verification workflow | Deliberation can shape requirements; does not replace review, measurement, release or safety requirements |
| oss-contribute | External contributions | Use for approved upstream actions; peer agreement is not authority to publish |
| ApolloOffice or other agent orchestration | Execute scoped, authorized work | Provide a concise brief after an actual implementation decision; no automatic dispatch from a peer assessment |

For a traditional audit, use the project's own audit report format and verify findings. Deliberative review becomes useful when the owner wants the implications, alternative directions, new opportunities or a substantive response to those findings. It does not replace severity-ranked defect audits.

## Fencecraft-shaped adaptation

A project that already keeps a single plan, a separate accepted-decision log, and dated external audits can continue doing so. Record a review as reasoning or proposals only if requested. Do not create another source of truth or turn the owner's exploratory preferences into an accepted decision. Read the current plan and governing instructions before starting; if the existing question tool requires constrained options, use it for actual decisions, and ask the owner whether they want open exploratory questions in conversation instead.

## Toolbox contribution checklist (when authorized)

1. Trial the skill in its installed location; merge with any existing version rather than overwrite it.
2. Compare installed and repository copies and choose the maintained source. The Toolbox's current convention makes the installed Claude skill authoritative in day-to-day use.
3. Copy the skill folder under `skills/deliberative-review/`; ensure folder and frontmatter name match. Keep personal preferences, private paths, credentials and raw private transcripts outside the portable skill.
4. Add a concise entry to the Toolbox root Skills table. The existing `skills/README.md` already describes the standard layout; don't rewrite it unnecessarily.
5. Run the optional behavioral cases on the available models. Record actual outcomes, including failures; don't label unrun cases as passed.
6. Review the diff and publish only under the owner's actual authorization and repository instructions. Installation, repository changes and publishing are different actions.

Suggested Toolbox table row (adapt to the existing table):

```markdown
| [**deliberative-review**](skills/deliberative-review/) | Independent agent-to-agent reasoning, constructive disagreement, owner intent, evidence and decision authority; works through manual chat relays or coding agents without a required orchestration stack. | Engineering/product design reviews |
```
