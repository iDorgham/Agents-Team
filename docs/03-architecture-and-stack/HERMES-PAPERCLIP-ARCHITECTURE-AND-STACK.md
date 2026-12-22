# Hermes Agent + Paperclip Architecture, Full Stack Map & Workflow Enhancements

**Scope:** How **Paperclip** and **Hermes Agent** fit together to power MediaBubble, how your complete 8-tool stack (**Paperclip, Hermes Agent, T3 Code, Codex, Claude Code, Google Antigravity, OpenBot/OpenCode, Nubo Bot**) collaborates without overlap, suggested architectural edits, and complementary AI/automation apps to elevate marketing, design, and advertising delivery.

---

## 1. How Paperclip and Hermes Agent Fit Together

Think of **Paperclip** as the **Agency Operating System (Control Plane)** and **Hermes Agent** as the **Autonomous Specialist Runtime (Worker Engine)**:

| Layer | Paperclip (Control Plane) | Hermes Agent (Execution Runtime via `hermes_local`) |
|---|---|---|
| **Core Job** | Org chart, 10 departments, 38 role identities, client projects, tasks, dependencies, monthly budgets, approval gates, audit logs | Executes assigned tasks in single-query mode (`hermes chat -q ...`) with 30+ built-in tools, FTS5 session search, filesystem checkpoints, and multi-provider routing |
| **Memory & State** | Company/project/task source of truth, approval history, cost tracking | Per-agent persistent session (`persistSession: true` via `--resume`), tagged as `tool` source so it doesn't clutter interactive CLI history |
| **Skills Boundary** | **Company Skills Library** — holds all 38 MediaBubble role `SKILL.md` files, assigned strictly per agent via `desiredSkills` | **Native Global Skills (`~/.hermes/skills/`)** — read-only in Paperclip UI, always loaded; reserve exclusively for shared utility/tool skills (e.g., `parallel-cli`, `pptx-author`, `design-md`) |
| **Safety & Isolation** | Enforces reporting lines, budgets, human-approval workflows, runtime-scoped secrets | Enforces per-agent `toolsets` (`file`, `web`, `terminal`), `checkpoints: true` rollback, `worktreeMode`, and `skills.write_approval: true` |

### Why This Pairing Is Ideal for MediaBubble
1. **Zero Duplicate Bots per Model Provider:** You define 1 role in Paperclip (e.g., `visual-art-direction`) and let Hermes route to Codex, Claude, OpenRouter, or local models without maintaining 4 copies of the same agent.
2. **Progressive Token Efficiency:** Paperclip injects only the agent's `AGENTS.md`, `SOUL.md`, and assigned role `SKILL.md`; Hermes loads utility skills on demand, keeping per-task token burn predictable.
3. **Built-In Governance:** Paperclip's built-in `hermes_local` adapter captures stdout/stderr, parses token usage and cost, converts Hermes output into clean Markdown transcripts, and returns results to the Paperclip approval queue—no custom glue code required.

---

## 2. Full 8-Tool Stack Role Map (No Overlap, Clear Boundaries)

| Tool | Assigned Role in MediaBubble | Boundary / Rule |
|---|---|---|
| **Paperclip** | Central agency control plane (org chart, client projects, tasks, budgets, approvals, company skills) | Run privately on loopback / Proxmox Linux VM behind Tailscale; never expose directly to public internet |
| **Hermes Agent** | Primary worker runtime for all 10 departments (research, SEO/AEO/GEO, brand, content, ad proposals, BI, QA) | Single installation on the Paperclip host; use `hermes_local`; enable `write_approval` for skills & memory |
| **T3 Code** | Dedicated local application-development IDE/workspace for Dept 08 (microsites, landing pages, tracking scripts, web apps) | Always run in a dedicated Git branch or worktree; never edit the same worktree concurrently with a Paperclip agent |
| **Codex** | Default coding provider inside T3 Code + optional subscription-backed Hermes provider | Respect subscription limits; in Paperclip prefer ACP route and keep approval-bypass disabled |
| **Claude Code** | Secondary coding/architecture reviewer in T3 Code + high-craft copy/strategy model option | Use for second-opinion PR reviews and complex creative/editorial reasoning; no duplicate permanent Paperclip agents |
| **Google Antigravity** | Optional Google-authenticated runtime in T3 Code (and via Hermes `antigravity-cli` skill) | Trial on isolated tasks first; ideal for Google ecosystem / Gemini-native tasks once model availability is verified |
| **OpenBot (OpenBot.run) / OpenCode** | **OpenBot.run:** Local-first personal/studio agent workspace for interactive desktop routines, ad-hoc plugin workflows, and local operator assistance. **OpenCode:** Multi-provider routing alternative in T3 Code | Keep OpenBot for local operator-assisted routines & Marketplace plugins that don't belong in Paperclip's multi-client company DB; keep OpenCode as a flexible provider router in T3 Code |
| **Nubo Bot** | Separate cloud computer assistant for browser-heavy tasks & cloud-connected business apps | Treat as a **separate EU cloud data boundary**; use manual sanitized handoffs; never send unreleased client PII or secrets until permissions are audited |

---

## 3. Suggested Architectural Edits & Changes

1. **Unify Reporting Lines in Legacy Files:** Update `agents/hermes-roster/MANIFEST.json` and `agents/seo-aeo-geo/README.md` so `search-growth-manager` reports to `studio-orchestrator` and `independent-qa-reviewer` reports directly to Dorgham.
2. **Switch Default Skill Provisioning to Paperclip-Managed API or Workspace-Scoped Import:** Use `scripts/deploy-paperclip-departments.py` (`--skill-mode managed-api`) so Paperclip versions every `SKILL.md` cleanly and avoids workspace-boundary `403` errors across Windows ↔ Linux VM paths.
3. **Restrict Hermes `toolsets` per Role (Least Privilege):** Do not leave `toolsets` unset (default = all tools). Our deployment scripts already restrict governance/copy/brand roles to `file`, research/SEO/social-manager roles to `file,web`, and engineering roles to `file,terminal` with `worktreeMode: true`.
4. **Enforce `persistSession` Isolation per Client:** Because Hermes `--resume` preserves session memory, **either** reset/scope sessions per client project **or** set `persistSession: false` on shared multi-client roles until per-client Hermes profiles (`~/.hermes-profiles/<client>`) are configured—otherwise Client A's context can bleed into Client B's run!
5. **Add a 2-Loop QA Escalation Cap:** Stop autonomous Guardrail ↔ Specialist revision loops after 2 rejections and escalate to Dorgham.

---

## 4. Complementary AI & Automation Apps That Enhance MediaBubble

To bridge the 5 human-first gaps in `EXPANSION-CAPABILITIES.md` and supercharge marketing, design, and advertising execution, consider adding these tools in stages:

| Category | Recommended App / Tool | How It Fits Paperclip + Hermes | When to Add |
|---|---|---|---|
| **Deterministic Workflow Automation** | **n8n (self-hosted on Proxmox VM)** or **Make** | Handles webhooks, scheduled data pulls (GA4, GSC, Meta Ads, CRM), Slack/Telegram notifications, and human-approved publishing pipelines—much cheaper and more reliable than burning LLM tokens on polling | Wave 2–3 |
| **Visual & Motion Asset Production** | **ComfyUI (local GPU / Fal / Replicate)** + **HyperFrames** + **Canva / Figma** | Turns Dept 05's art-direction prompts and motion specs into clean, text-free source imagery, kinetic HTML-to-MP4 videos, and editable client layouts | Wave 3 |
| **Social Scheduling & Approval Queue** | **Postiz (open-source, self-hosted)** or **Buffer / Metricool** | Dept 06 (`social-publishing-calendar`) outputs schedule-ready packets into a draft queue; Dorgham clicks Approve to publish without giving agents live posting keys | Wave 3 |
| **SEO / SERP / Scraping Data Layer** | **Firecrawl** + **Scrapling** + **Semrush / Ahrefs MCP** | Gives Dept 03 & Dept 04 real, cited SERP, crawl, and competitor data instead of relying on stale LLM memory | Wave 2 |
| **LLM Cost & Quality Observability** | **Langfuse (self-hosted on Proxmox)** or **Helicone** | Gives Dept 09 (`ai-workflows-prompt-ops`) real traces, token-spend breakdowns by department, latency, and prompt A/B evals | Wave 4 |
| **Private Networking & Secrets** | **Tailscale** + **1Password CLI (`op`) / Infisical** | Securely accesses Paperclip & n8n on your Proxmox Linux VM from Windows without public port exposure, and injects API keys at runtime without ever writing secrets into prompts | Wave 1 (Day 1) |
| **Client Reporting & BI Dashboards** | **Metabase (self-hosted)** or **Looker Studio** + **Google Workspace** | Gives Dept 09 (`attribution-bi-analyst`) and Dept 04 (`client-reporting-delivery-coordinator`) live, reproducible client scorecards | Wave 3–4 |
