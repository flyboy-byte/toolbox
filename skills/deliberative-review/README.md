# Deliberative review

A portable reasoning skill for owners working with multiple AI agents: one agent may build, another may independently question its direction, and the owner supplies practical judgment. It captures the productive middle between a conventional audit, a design review and an open-ended conversation.

## What makes it different

A normal chat model and a coding agent have different access, responsibilities and context. The chat reviewer can challenge product assumptions and interpret intent; the coding agent can answer from the actual implementation. The owner relays messages when useful. No automated swarm, API, additional coding-agent credits, scripts or second coding environment are necessary. The method also works with two coding agents or fresh sessions, but separate models alone do not guarantee independent reasoning.

The workflow deliberately enforces **provenance and authority** more strongly than conversational form. A review is not an implementation request, and agreement is not approval. It encourages useful disagreement, corrections, discovery and open-ended owner questions without requiring a fixed number of turns.

## Install

The folder follows the Toolbox convention: `SKILL.md` is the model-facing entry point, `README.md` is for people, and optional deeper material is in `reference/`.

Extract the ZIP. For Claude Code's user-level skills, from the directory containing the extracted folder:

```sh
mkdir -p ~/.claude/skills
cp -r deliberative-review ~/.claude/skills/
```

For a project-local install, copy the folder into the project's `.claude/skills/`. For agents using the `.agents/skills/` convention, place the same folder in the appropriate project skill directory. Verify the target agent's discovery conventions; don't assume every product automatically loads skills. Prefer one maintained source and synchronized copies over multiple independently edited variants. If a folder with the same name exists, inspect and merge it rather than overwrite it.

For an ordinary chat with no skill loader, attach or paste `SKILL.md`, or use the short portable opener in [reference/relay.md](reference/relay.md). The reviewer does not need shell access; it must state what it can and cannot verify.

## Use

Examples of natural invocations:

- "Do a deliberative review of this design with me."
- "Here's Claude's response. Challenge it and give me something worth sending back."
- "Be the independent reviewer. Don't speak for me."
- "Before the next sprint, work through the underlying product questions."
- "We agree on the basics. What new opportunity emerges?"

Start with the question at hand and paste a substantive response into the other session. Return its reply without editing it to sound like an owner instruction. Interject your own views when the questions concern your experience or choices. Ask for synthesis when the exchange has converged or an experiment is the next step.

## Contents

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Runtime reasoning instructions; mandatory provenance and authority boundaries |
| [reference/relay.md](reference/relay.md) | Copyable openers, peer responses, handoffs and resume patterns |
| [reference/integration.md](reference/integration.md) | AGENTS.md snippet, interaction with existing skills, toolbox installation/publishing guidance |
| [reference/sources.md](reference/sources.md) | Source references and design rationale |
| [examples/worked-exchange.md](examples/worked-exchange.md) | Condensed illustration of an exchange that changes the problem |
| [evals/cases.md](evals/cases.md) | Behavioral fixtures for testing different agents and future skill revisions |

## Status

Version 0.1.1, 2026-12-08. Drafted from an actual owner-mediated engineering exchange and compared against existing Toolbox and project skill conventions. 0.1.1 narrows the trigger to relayed and multi-agent reviews (so ordinary design questions don't start one) and lets reversible investigation run within authority already given. Packaging and internal links were checked; cross-model behavioral evaluations (`evals/cases.md`) have not been run yet.
