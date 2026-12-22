# AI stack review: running the MediaBubble AI team

**Date:** 22 December 2026
**Type:** read-only research. Nothing was installed, upgraded, signed in or run against a live service.

## Verdict

| Question | Answer |
|---|---|
| Are Paperclip + Hermes Agent the right core? | Yes. Paperclip manages the team; Hermes does the work. |
| Are they enough on their own? | Enough for a pilot that drafts, researches and reviews. Not enough to finish design, publishing or reporting work without connected tools. |
| Are they ready today? | No. No agent has been deployed or tested live. |
| Does T3 Code help? | For development work (Department 08) only. It does not improve marketing or design work. |
| What else is needed? | Business model accounts, a spend cap, a secrets manager and one system of record. Few new apps. |

## System of record: MediaBubble Launcher

**Decided by the owner, 22 December 2026.** The Launcher holds tasks and approvals. Paperclip only runs agent work.

- Client tasks start in the Launcher. A Paperclip task is a working copy that points back to it.
- Drafts return to the Launcher for approval. A Paperclip approval alone does not authorize sending, publishing or spending.
- How the two exchange tasks is not designed yet. For the pilot, copy them by hand.

The reason is in the [GitHub workflow audit](GITHUB-ORG-WORKFLOW-AUDIT-2026-12-22.md): the Launcher already covers tasks, CRM, approvals and chat.

## The core tools

| Tool | On this PC | Latest release | Notes |
|---|---|---|---|
| Paperclip | 2026.1117.0 | 2026.1221.0 | Upgrade before the pilot. The new release adds Emergency STOP, a cap on attempted runs and more native connectors. |
| Hermes Agent | v1.0.8 | v1.0.8 | Current. The four newest advisories are fixed in versions below this one. |
| T3 Code | Desktop app present | v0.1.17 stable | Still pre-1.0 and changes daily. |

Cautions:

- Paperclip has had several critical security advisories (April and July 2026), all published before the installed version. Keep it on localhost or a private network.
- Paperclip's Claude Code adapter skips permission prompts by default. Its Codex classic CLI engine does too when the setting is left unset. Set both explicitly before using those adapters.
- Paperclip's new "subscription-only" billing policy refuses API keys. Leave it off if you follow the provider advice below.
- The deployer already turns off shared sessions, limits tools per role and keeps heartbeats off. Keep it that way.
- The deployer applies **one provider and model to all 38 agents**. Using different models per role needs a small change.

## Providers

Claude, OpenAI and Google supply models. Codex, Antigravity and OpenCode are tools that run them.

| Provider | Use it for | How to connect for agency work | Watch out |
|---|---|---|---|
| Claude | Strategy, copy, QA, code review | API key | A personal subscription is for ordinary individual use in Claude Code. Through Hermes it needs a Max plan plus paid extra usage. |
| Codex (OpenAI) | Coding, research, operations | Your ChatGPT sign-in for a personal pilot; API key for scheduled or client work | OpenAI recommends API keys for automation. |
| Antigravity (Google) | Optional coding tool in T3 Code | Gemini API key for agents | Terms forbid using its sign-in token directly in other software; wrapping the official tool is allowed. Consumer accounts may use your data to improve Google products. |
| OpenCode | Optional second coding tool or model router | Needs a model account behind it | Not a model supplier itself. |

The connection advice is an interpretation of the published terms, not legal advice.

Paperclip's Hermes adapter page does not list Google or OpenCode as providers. Test that route before relying on it.

## Should you use T3 Code?

Use it if developers will switch between two or more of Claude, Codex, Antigravity and OpenCode: one window, separate Git worktrees. If one tool covers the work, its own app is enough. Never let T3 Code and a Paperclip agent edit the same worktree.

## Other applications

| When | Tool | Why |
|---|---|---|
| Before the pilot | 1Password CLI or Infisical | Keeps keys out of prompts and files |
| Pilot | Paperclip's own connectors (Figma, Canva, HubSpot, Dropbox, Buffer) | Try these before adding another system |
| Pilot | Firecrawl (Ahrefs or Semrush if already paid for) | Cited research instead of model memory |
| Later, only if needed | n8n | Scheduled, rule-based jobs that need no model. Source-available, not fully open source |
| Later, only if needed | Postiz or Buffer | Approval queue for social posts |
| Later, only if needed | Langfuse | Detailed cost and quality tracing |
| Leave out for now | Nubo Bot, OpenBot | Extra data boundary and overlap; not researched again in this review |

Paid services need spend approval. Prices were not checked.

## Suggested pilot

1. Copy pilot tasks from the Launcher by hand and record approvals there.
2. Upgrade Paperclip.
3. Set one provider, one pinned model and a monthly cap.
4. Run `--live-dry-run`, then deploy **two or three agents**, not 38 (for example content writer and quality review).
5. Use non-sensitive work for two weeks. Track drafts accepted with light edits, revision loops and cost per task.
6. Add departments only when those numbers are acceptable.

## Not verified

- No live run of Paperclip, Hermes, T3 Code or any provider sign-in.
- Prices, plan limits and Arabic-language quality were not checked.
- OpenAI's guidance was read partly through a summary.

## Sources

- [Paperclip releases](https://github.com/paperclipai/paperclip/releases) and [security advisories](https://github.com/paperclipai/paperclip/security/advisories)
- [Paperclip adapters](https://docs.paperclip.ing/reference/adapters/overview/), [Hermes](https://docs.paperclip.ing/reference/adapters/hermes/), [Claude Code](https://docs.paperclip.ing/reference/adapters/claude-code/), [Codex](https://docs.paperclip.ing/reference/adapters/codex/), [Antigravity](https://docs.paperclip.ing/reference/adapters/antigravity/)
- [Hermes releases](https://github.com/NousResearch/hermes-agent/releases), [advisories](https://github.com/NousResearch/hermes-agent/security/advisories) and [providers](https://hermesagent.com/docs/integrations/providers)
- [T3 Code](https://github.com/pingdotgg/t3code)
- [Claude Code legal and compliance](https://code.claude.com/docs/en/legal-and-compliance)
- [OpenAI Codex authentication](https://learn.chatgpt.com/docs/auth)
- [Antigravity terms](https://antigravity.google/terms)
- [OpenCode providers](https://opencode.ai/docs/providers/)
