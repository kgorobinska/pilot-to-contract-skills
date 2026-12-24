# Pilot to Contract: GTM skills for AI companies selling to enterprise

Free, practical skills for the hardest part of selling AI to enterprise buyers: getting from first meeting to signed contract. Healthcare first, useful anywhere buying committees are complex.

Each skill works two ways:
- **As an AI skill:** your assistant follows it step by step. The skills use the open [Agent Skills](https://agentskills.io) format, so they aren't tied to one AI model.
- **As a plain playbook:** read the `SKILL.md` and use it yourself.

Written by **Oksana Meier**.

## The map

The skills follow the Pilot to Contract map. Stages marked "open" don't have a skill.

| Stage | What happens | Skill |
|---|---|---|
| 00 | Why pilots die | open |
| 01 | Pick the accounts worth winning | [target-account-builder](skills/target-account-builder/SKILL.md) |
| 02 | Map the buying committee | [buying-committee-mapper](skills/buying-committee-mapper/SKILL.md) |
| 03 | Say it per role | [role-based-messaging](skills/role-based-messaging/SKILL.md) |
| 04 | Run the pipeline engine | open |
| 05 | Design the pilot: success criteria and price | [pilot-success-criteria](skills/pilot-success-criteria/SKILL.md) |
| 06 | Find and arm the champion | open |
| 07 | Pass IT, security and AI governance review | open |
| 08 | Prove value: the business case | [pilot-business-case](skills/pilot-business-case/SKILL.md) |
| 09 | Procurement and legal | open |
| 10 | Contract and rollout | open |
| 11 | Expand across the enterprise | open |
| 12 | The AI-native GTM stack | open |

## How to use a skill

Copy the whole skill folder, not only `SKILL.md`, because some skills use extra files. The assistant picks a skill when your request matches its description.

| Tool | Where the skill folder goes |
|---|---|
| Codex | `~/.agents/skills/`, or `.agents/skills/` in a project ([docs](https://developers.openai.com/codex/skills)) |
| OpenClaw | `~/.agents/skills/`, or `skills/` in your workspace ([docs](https://docs.openclaw.ai/tools/skills)) |
| Grok Build | `~/.agents/skills/` or `~/.grok/skills/`, or `.grok/skills/` in a project ([docs](https://docs.grok.com/build/features/skills-plugins-marketplaces)) |
| Claude Code | `~/.claude/skills/`, or `.claude/skills/` in a project |
| Claude apps | Zip the folder and upload it as a skill ([steps](https://support.claude.com/en/articles/12512180-use-skills-in-claude)) |

**Any other AI chat, such as Grok or ChatGPT:** attach or paste `SKILL.md` and the files in its `references/` folder, then write your request. The calculation script is optional, because the formulas are in the skill.

**No AI:** open the `SKILL.md` and follow it as a checklist.

## Principles behind every skill

- **No invented facts.** If information is missing, the skill says "unknown" or "[proof needed]" and lists its assumptions.
- **The customer's numbers first.** Targets and business cases come from the buyer's own baseline.
- **Personal data stays out.** The skills tell the assistant not to ask for personal data (PII) and to use roles instead of names. They can't stop you from pasting it, so never enter patient data, and remove names, contact details and other personal data from anything you share.

## Feedback

Found something wrong or missing? [Open an issue](https://github.com/kgorobinska/pilot-to-contract-skills/issues).

## License

[CC BY 4.0](LICENSE): use, share and adapt freely, with credit to Oksana Meier and a link to this repository.
