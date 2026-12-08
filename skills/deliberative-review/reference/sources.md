# Design sources and rationale

The skill is newly authored from an owner-mediated chat-to-coding-agent exchange in December 2026. Existing repository skills were inspected to fit the owner's established workflow, not copied wholesale. Links below refer to the inspected public repository paths; branch contents may subsequently change. Blob identifiers are included where retrieved to identify specific source versions.

| Source | What it contributed |
| --- | --- |
| [Toolbox skills convention](https://github.com/flyboy-byte/toolbox/blob/master/skills/README.md) | Self-contained folder, matching name/frontmatter, human README, installed copy as working source, no private data. Blob `be4172394746a24046c562378b2151d65725c19c`. |
| [Toolbox CLAUDE.md](https://github.com/flyboy-byte/toolbox/blob/master/CLAUDE.md) | Repository layout, synchronization and publishing conventions. Blob `f72d26cf129fd9836131dc53e80bcac1ad26da48`. |
| [Toolbox global instruction example](https://github.com/flyboy-byte/toolbox/blob/master/dotfiles/claude-code/CLAUDE.md) | Separate state, reasoning and operational documentation; resume with verified context; reversible work vs commitments; compact evidence. Blob `e455790895277648b3a812c3cd7303aab3b9cac0`. |
| [plan-scaffolding](https://github.com/flyboy-byte/toolbox/blob/master/skills/plan-scaffolding/SKILL.md) | Explicit unknowns, primary research vs external research, real evidence for phase gates, no invented business case. Blob `a4621fac49f7b65ac8ab28be1659e96126c41975`. |
| [pcb-design](https://github.com/flyboy-byte/toolbox/blob/master/skills/pcb-design/SKILL.md) | Source-qualified engineering claims, distinction between draft and built artifacts, independent audit and owner constraints. Blob `ad2a16d9a4f44817403e2c1ec0618ce9e8450ba9`. |
| [readme](https://github.com/flyboy-byte/toolbox/blob/master/skills/readme/SKILL.md) | Check actual artifacts rather than assuming status; clear trigger and non-trigger language. Blob `28b1fe11a11bf98acd5498c46b4077f5bba690a7`. |
| [Fencecraft cold-read](https://github.com/flyboy-byte/fencecraft/blob/main/.agents/skills/cold-read/SKILL.md) | Fresh eyes, checking reader claims before using them, owner participation. Blob `814a1d66352c92fe1ce5f975cd1cf4c0e9565732`. |
| [Fencecraft design-review](https://github.com/flyboy-byte/fencecraft/blob/main/.claude/skills/design-review/SKILL.md) | Conversational review, challenge own design, facts vs assumptions, leanings vs rulings. |
| [Fencecraft AGENTS.md](https://github.com/flyboy-byte/fencecraft/blob/main/AGENTS.md) | Model-agnostic instructions, outside audits as proposals, existing authority and provenance boundaries. |
| [oss-contribute](https://github.com/flyboy-byte/oss/blob/main/skill/oss-contribute/SKILL.md) | External commitments and maintainer-facing actions require actual authority; project-specific rules and verified evidence. Blob `8b4b4d234e2ccb71362da5ede9a413951e363388`. |
| [SolidCraft checking](https://github.com/flyboy-byte/solidcraft/blob/main/skills/solidcraft-checking/SKILL.md) | Test actual behavior; a clean tool result does not prove a design correct. Blob `2ee521ccbdf7727645defd102a449139b40be248`. |
| [ApolloOffice skill](https://github.com/flyboy-byte/ApolloOffice/blob/main/tools/skill/apollo-office/SKILL.md) | Concise briefs that preserve the knowledge missing from fresh workers; separate review from authorized execution. Blob `25b587bd3fc9652939a6a9de786d483000509090`. |

## Deliberate differences from existing skills

Cold-read is about documentation comprehension. Design-review is a structured owner/subsystem conversation. Deliberative-review is about exchanging independent reasoning and developing understanding that neither agent initially possessed. It does not require a report, a question tool, a second coding agent, automatic dispatch, new project scaffolding or any particular provider.

The exchange itself is the main artifact unless the owner wants a durable synthesis. A chat-only reviewer can contribute high-value reasoning even without direct implementation access. Its knowledge limits must be visible. The implementing agent's access to a repository gives it evidence, not superior authority over the owner's intent. This division is a design feature, not an assumption that any provider is inherently better at a role.

The portability rules deliberately exclude the original private transcript, personal configuration, internal host details, and unapproved project specifications. The illustrative case retains the reasoning pattern without those details.
