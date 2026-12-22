# Recommended setup for your marketing and creative agent toolkit

**Recommendation:** Keep each product in its own role. Use Paperclip as the local work board for your marketing and creative team, run Hermes as one of its agent runtimes, use T3 Code separately for coding and digital-production tasks, and keep Nubo Bot as a separate cloud workspace for browser and connected-app work. Do not install or configure another copy of a provider CLI when one is already on the PC.

## What each product should do

| Product | Recommended job | Why it fits |
|---|---|---|
| Paperclip | Local task board, team structure, budgets, and approvals for ongoing campaigns | It is a control plane that assigns work to agent runtimes through adapters, including Hermes, Codex, Claude Code, OpenCode, and Google Antigravity. [1] [2] |
| Hermes Agent | Paperclip's first general-purpose research, planning, drafting, and review agent | Paperclip has a built-in Hermes adapter. Hermes brings persistent memory, tools, skills, and support for several model providers. [3] [4] |
| T3 Code | Separate workspace for landing pages, campaign microsites, analytics scripts, and other code-based production | T3 Code runs local coding agents through one interface. Its provider list includes Codex, Claude Code, Antigravity, and OpenCode. [5] |
| Codex | Start as the default coding runtime in T3 Code; optionally use its subscription login for one Paperclip or Hermes test | T3 Code and the Paperclip Codex adapter support Codex sign-in. Hermes also documents ChatGPT/Codex subscription sign-in. Use the account's own usage limits; do not assume unlimited usage. [6] [7] [8] |
| Claude Code | Keep as an optional second coding/review runtime in T3 Code | It is already discoverable on this PC. Use it when you prefer Claude's output or want a second opinion; no need to make it a separate permanent Paperclip agent at first. [5] |
| OpenCode | Keep as an optional provider-routing alternative in T3 Code | It is already discoverable on this PC and is supported by T3 Code and Paperclip. Add a specific model/provider only when its account or subscription is ready. [2] [5] |
| Google Antigravity | Keep as an optional Google-authenticated runtime in T3 Code | Its CLI is discoverable on this PC, and T3 Code has a dedicated Antigravity provider setup flow. Use Google's own sign-in and verify available models before assigning work. [5] [9] |
| Nubo Bot | Separate cloud assistant for browser tasks and its connected business apps | Nubo runs bots on Siteglade cloud computers and supports many app integrations. It is not the same runtime as a local CLI agent, so start with manual handoffs rather than assuming shared Paperclip/T3 sessions. [10] |

## Suggested starting team in Paperclip

Start with two agents, not one agent for every provider. Give each a distinct workspace and a narrow first assignment.

1. **Campaign planner — Hermes:** turns a brief into audience assumptions, a channel plan, deliverables, risks, and measurable goals. Require source links for research claims.
2. **Copy and QA — Hermes or Claude Code:** drafts copy and checks it against your brand rules, required claims, and the approved brief. Keep the first test to a draft, not a publication.

You remain the creative director and final reviewer. Add a third production agent only after you have a repeatable handoff for approved concepts into design files or a landing page. Keep final approval for publishing, ad spend, email sends, external messages, and changes to shared assets with you.

## Configure in this order

1. **Check existing sign-ins and versions.** A read-only PATH check found Node.js 26.13.1 and command entries for `codex`, `claude`, `opencode`, `t3`, `hermes`, `agy`, `paperclipai`, and `pnpm`. That confirms command-line entries exist; it does not confirm app versions, successful sign-ins, or whether Paperclip is currently running.
2. **Paperclip:** use the local, loopback-only setup for one-person use. Keep it on `localhost`; do not expose it to the public internet. Create the company, one project for a real campaign, and only the two agents above. Run each adapter's environment/authentication test before giving it real work. [1] [2]
3. **Hermes:** configure one provider and a modest usage limit, then test a harmless brief. Your Codex subscription is a reasonable first option if the official sign-in accepts your account. Keep secrets in the app's own sign-in flow; do not paste tokens into chat, agent prompts, or project files. [4] [8]
4. **T3 Code:** open its existing installation and configure providers one at a time: Codex first, then Claude Code, OpenCode, and Antigravity only if needed. Give coding threads a dedicated working folder or Git worktree. Avoid having T3 Code and a Paperclip agent edit the same repository at the same time. [5] [6] [9]
5. **Nubo Bot:** sign in separately and begin with its free Starter path if that is available in your app. Its product page says the separate seven-day Standard trial requires a payment method, so do not start that trial unless you want it. Connect only the apps needed for a task and keep approval on for account actions. Nubo says its task data runs on servers in the EU. [10]
6. **Test and expand:** run one non-sensitive task in each product. Check the result, workspace, provider usage, and approval behavior. Only then add more agents, integrations, or recurring routines.

## Cost and safety settings

Use your existing Codex subscription through the provider's supported login flow rather than entering an API key unless you specifically intend to use API billing. Check the plan's usage limits before running multiple agents or long tasks. T3 Code documents that it uses the installed provider's own sign-in; Hermes also supports ChatGPT/Codex subscription sign-in. [6] [8]

Paperclip's Codex adapter documentation warns that its classic CLI engine can bypass approvals and sandboxing when that setting is left unset. Prefer its default ACP route where supported, or explicitly keep the bypass disabled before unattended runs. Do not schedule automatic publication or connect an ad account with spend permissions during initial setup. [7]

Treat Nubo as a separate cloud data boundary. Avoid sending unreleased campaign material or customer data until you have reviewed its connected-app permissions and are comfortable with its cloud processing and account terms. [10]

## Current status and next action

The PC already has command-line entries for the provider and agent tools listed above, including Paperclip and Hermes. The next useful action is to inspect each app's version and sign-in state, then configure Paperclip locally and connect one Hermes agent. No software, credentials, or account settings were changed during this assessment.

## References

[1]: https://docs.paperclip.ing/guides/getting-started/installation/ "Paperclip installation"
[2]: https://docs.paperclip.ing/reference/adapters/overview/ "Paperclip adapter overview"
[3]: https://docs.paperclip.ing/reference/adapters/hermes/ "Paperclip Hermes adapter"
[4]: https://hermes-agent.nousresearch.com/docs/getting-started/quickstart "Hermes Agent quickstart"
[5]: https://github.com/pingdotgg/t3code/blob/main/docs/user/install.md "T3 Code installation and providers"
[6]: https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-codex.md "T3 Code Codex provider"
[7]: https://docs.paperclip.ing/reference/adapters/codex/ "Paperclip Codex adapter"
[8]: https://hermes-agent.nousresearch.com/docs/integrations/providers "Hermes Agent model providers"
[9]: https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-antigravity.md "T3 Code Antigravity provider"
[10]: https://siteglade.com/NuboBot "Nubo Bot product overview"
