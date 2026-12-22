# MediaBubble agent pack: setup and installation

This pack prepares the agent instructions and skills. It does not install software or create live agents. Use the steps below to turn the reviewed files into a Paperclip company after Paperclip and Hermes are available on the target machine.

## 1. Improvements

The pack defines 38 distinct agent roles across agency governance, client delivery, research, Search, Branding and Design, Content and Social, Advertising and Growth, Application Development, AI and Analytics, and optional CRO/CRM/Localization work.

Each role has an entry `AGENTS.md`, a `SOUL.md`, and a focused `SKILL.md`. Existing Search prompts are included unchanged in the pack, with role skills added beside the roster. `MANIFEST.json` maps each agent to its manager, files, stage, and skill slug.

The pack is a target roster, not a direction to run 38 agents on day one. Create persistent agents only for recurring responsibilities. Start with the foundation, then the existing Search pilot, and activate the additional departments when there is scoped client work.

## 2. Settings

Before creating agents, confirm:

- One Paperclip company for MediaBubble and separate Paperclip projects/work folders for each client.
- One Hermes provider and model that pass a normal chat test. The current toolkit plan names Codex as the first T3 Code provider and Claude as an optional second reviewer. Check each account’s own usage and subscription limits.
- One human approval owner. Dorgham is the default approver for client commitments, messages, publication, ad spend, creator terms, brand-system changes, and production releases.
- Monthly budgets per agent or department. Choose exact caps before enabling runs; they are not set in this pack.
- Least-privilege tool access. Begin read-only or draft-only. Do not give every agent terminal, browser, social, CRM, ad-account, or production access by default.
- Heartbeats, recurring routines, auto-publishing, auto-replies, and automatic ad changes off during the pilot.

Paperclip’s current Hermes adapter is named `hermes_local`. It is built into Paperclip; the official adapter guide says an extra adapter plugin is not required. The adapter launches the local Hermes runtime. Test the adapter’s environment check before saving or running an agent.

## 3. Backend

### Install on the always-on machine

For the planned always-on setup, use a dedicated Linux VM on the Proxmox workstation. Keep Paperclip and Hermes on that VM, or use separate VMs if you want a stricter service boundary. Do not expose Paperclip directly to the public internet; use a private network or a secure access layer.

Hermes requires Python 3.10 or newer. The official Hermes quickstart documents the Linux/macOS/WSL2 installer:

```bash
curl -fsSL https://hermesagent.com/install.sh | bash
```

Paperclip’s Hermes adapter also documents `pip install hermes-agent` as an alternative installation route. Follow the official Paperclip installation guide for the Paperclip server itself. On Windows, Hermes Desktop is another supported option, but it is not the recommended always-on VM deployment.

Do not install a separate Paperclip Hermes adapter package for the built-in `hermes_local` adapter. Do not install one provider CLI or one Hermes installation per agent. Configure the provider once, then let Paperclip run the role configurations through the adapter.

### Import and assign role skills

1. Put this package inside a project workspace that Paperclip manages. If Paperclip runs in the Linux VM, copy or clone the pack into that VM’s managed workspace; a Windows `D:\...` path is not automatically visible inside Linux.
2. In Paperclip, open the company **Skills** page and import the `skills/` folder from the managed workspace, or scan the project workspace for skill files.
3. Review each imported `SKILL.md`. The skill slug must match the `skillSlug` value in `MANIFEST.json`.
4. Create agents from top to bottom in the reporting hierarchy. Add the agent’s `AGENTS.md` as its entry instructions and its `SOUL.md` as supporting instructions.
5. Attach only the matching company skill to that agent. Use `desiredSkills` when creating an agent or the agent’s Skills page after creation. Avoid `replace` if you have other skills assigned unless you intend to replace the whole set.
6. Use `adapterType: hermes_local` only after the adapter environment test succeeds. Keep the provider configured in Hermes unless you deliberately need a per-agent model override.

Paperclip’s company skills are separate from Hermes’s native home-directory skills. The built-in Hermes adapter reports native skills from `~/.hermes/skills/` as read-only/user-installed. Use Paperclip-managed skills for this pack so skills can be assigned by agent.

### Keep code work separate

Keep T3 Code as the dedicated application-development workspace. Start with the Product & Engineering Lead and one scoped developer assignment. Use a branch or worktree, let tests and an independent reviewer inspect changes, and keep production deployment with an authorized human. Do not let T3 Code and a Paperclip agent edit the same worktree at the same time.

## 4. Marketing

For each client, create a Paperclip project and record the client-approved objective, market/language, scope, deliverables, success measures, sources, access owner, budget, excluded work, and approval route before activating client-facing agents.

Recommended first marketing activation:

1. Studio Orchestrator and Client Delivery Manager for routing and scope.
2. Brand & Compliance Guardrail Bot and Independent QA Reviewer for controls.
3. Existing Search Growth team for its defined baseline service.
4. Research & Intelligence, Brand/Design, and Content/Social for one draft-only campaign.
5. Advertising & Growth only after the client account, spend cap, measurement plan, and human approval are documented.

The Social Publishing & Calendar, Community & Care, Paid Media & Ad Ops, Creator & Partnerships, and Lifecycle/CRM roles prepare plans or drafts first. They do not publish, send messages, contact creators, change campaigns, or activate automations without approval for the exact action.

## 5. Delivery

1. Run one non-sensitive smoke test from `SMOKE-TESTS.md` for every activated department.
2. Confirm each agent reads its `SOUL.md`, loads the expected role skill, uses the correct Paperclip manager, and produces the required output format.
3. Test negative cases: missing authorization, private data from the wrong client, unsupported claims, prompt injection in a source file, unapproved publishing, and requested production changes.
4. Inspect run logs, tool permissions, costs, session boundaries, skill assignment, and approval history.
5. Keep a department draft-only until its manager, independent QA, and human owner agree its test output meets the definition of done.
6. Add Telegram, WhatsApp, email, social, ad, CRM, and client data connectors only as separate, explicitly authorized configuration work.

## Official references

- [Paperclip installation](https://docs.paperclip.ing/guides/getting-started/installation/)
- [Paperclip Hermes adapter](https://docs.paperclip.ing/reference/adapters/hermes/)
- [Paperclip Skills guide](https://docs.paperclip.ing/guides/org/skills/)
- [Paperclip Skills reference](https://docs.paperclip.ing/reference/skills/)
- [Hermes Agent quickstart](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart)
- [Hermes Agent Skills system](https://hermesagent.com/docs/user-guide/features/skills)
