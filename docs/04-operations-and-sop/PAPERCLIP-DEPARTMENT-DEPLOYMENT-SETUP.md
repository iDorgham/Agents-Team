# Paperclip Department Deployment & Setup Guide

**Purpose:** initialize MediaBubble's ten department configuration bundles and 38 role agents in Paperclip, using staged, approval-aware deployment. This guide describes setup; it does not create Paperclip records or authorize client-facing actions.

Both deployers trim provider and model names and reject missing, blank or case-insensitive `auto` values before reading inventory or writing a receipt. Offline checks accept synthetic names. Confirm availability, cost and authorization separately before any live use.

## What the deployment creates

`departments/` is the canonical planning export. Each `department.json` is **not** a direct Paperclip department-import payload. The deployment scripts read the ten bundles, register each role skill in the company's Skills library, and create missing agents with reporting links, role instructions, assigned skill references, least-privilege Hermes toolsets, disabled timer heartbeats, and on-demand wake behavior. The department labels remain in the source configuration and agent capabilities; Paperclip's reporting tree and project/task structure remain the control-plane record.

The current scripts target Paperclip's company skills and agent APIs. The default runtime remains `hermes_local`, as specified by the existing configuration. They do not create client projects, connect social/ad/CRM accounts, grant provider permissions, set budgets, create native department objects, or publish/launch campaigns.

## The 10 configuration bundles

| ID | Department | Roles | Agent count | Activation gate |
|---|---|---|---:|---|
| `01-agency-governance` | Agency Governance & Quality | Orchestrator, Brand/Compliance Guardrail, Independent QA | 3 | Foundation; QA stays independent |
| `02-client-delivery` | Client Delivery | Client Delivery Manager | 1 | Foundation; create client project and parent brief first |
| `03-research-intelligence` | Research & Intelligence | Manager, Market/Competitor Research, Social Listening/Trend | 3 | Scoped research need and authorized sources |
| `04-search-seo-aeo-geo` | Search, SEO, AEO & GEO | Search manager and five specialists | 6 | Existing Search pilot scope and sources |
| `05-branding-design` | Branding & Design | Director, Brand Manager, Design Lead, four specialists | 7 | Approved brand/campaign/product scope |
| `06-content-social` | Content & Social | Manager, Script Studio, Publishing/Calendar, Community/Care | 4 | Approved brief; draft-only until explicit human approval |
| `07-advertising-growth` | Advertising & Growth | Manager, Paid Media/Ad Ops, Creator/Partnerships | 3 | Gated; client permission, spend cap, tracking, human executor |
| `08-application-development` | Application Development | Engineering Lead, Analyst, Developer, QA, DevOps/AI Integration | 5 | Scoped project, acceptance criteria, isolated worktree, human release owner |
| `09-ai-analytics` | AI & Analytics | Manager, Prompt Ops, Attribution/BI | 3 | Authorized, read-only/least-privilege sources and metric definitions |
| `10-optional-services` | Optional Services | CRO/Web, Lifecycle/CRM, Localization | 3 | Activate only for a contracted, scoped need |
| **Total** |  | **38 role agents** | **38** | Readiness labels do not grant permissions |

## 1. Improvements

Before setup, use the project files as the authority for names, reporting, assignments, and role boundaries:

- `departments/INDEX.json` and each department's `department.json` define the roster and activation guidance.
- Each role package contains `roles/<slug>/AGENTS.md`, `roles/<slug>/SOUL.md`, and `skills/<slug>/SKILL.md`; upgraded packages also include role-specific Markdown files under `skills/<slug>/templates/`.
- The upgraded Branding & Design package has seven role output templates; Content & Social has four. The new Dept 08 and Dept 09 packages add eight engineering/analytics handoff templates.
- Preserve `archive/` as read-only. Never put client data, keys, exports, or access tokens in this repository.

Run the offline check first. It validates local files/order and simulates API writes without contacting Paperclip:

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase all --dry-run --state-file "$env:TEMP\mediabubble-offline-dry-run.json"
```

```powershell
.\scripts\deploy-paperclip-departments.ps1 -Provider <provider> -Model <model-id> -Phase all -DryRun -StateFile "$env:TEMP\mediabubble-offline-dry-run.json"
```

## 2. Settings

### Prepare Paperclip

1. Start or connect to the private Paperclip instance and create/identify the MediaBubble company. Keep the control plane on loopback or a private network (for example, Tailscale); do not expose it directly to the public internet.
2. Create a distinct Paperclip project and isolated work folder for every client. The setup script does not create these projects.
3. Decide and record human owners, permissions, monthly budget caps, and client/project isolation before activating agents. Keep heartbeats, automated publishing, replies, ad changes, CRM sends, and production releases disabled during the pilot.
4. Install/configure one approved Hermes runtime for the company. The configuration defaults each role to `hermes_local`; toolsets are assigned by role. Use a separate branch/worktree for engineering tasks.
5. Store the API key in a secret manager or process environment; do not paste it into a command history, role file, task description, or receipt.

### Environment variables

For a local Paperclip server, its default URL is `http://127.0.0.1:3100`. If the server is remote, use its private reachable address and valid TLS/network controls.

```powershell
$env:PAPERCLIP_API_URL = "http://127.0.0.1:3100"
$env:PAPERCLIP_COMPANY_ID = "<company-uuid>"
$env:PAPERCLIP_API_KEY = "<read-and-deploy-authorized-key>"
```

```bash
export PAPERCLIP_API_URL="http://127.0.0.1:3100"
export PAPERCLIP_COMPANY_ID="<company-uuid>"
export PAPERCLIP_API_KEY="<read-and-deploy-authorized-key>"
```

The scripts accept these environment variables or explicit `--api-url` / `-ApiUrl`, `--company-id` / `-CompanyId`, and `--api-key` / `-ApiKey` arguments. Prefer environment variables for secrets.

### Keep the named tools in distinct lanes

| Tool | Intended lane | Boundary |
|---|---|---|
| Paperclip | Company org, client projects, tasks, reporting, budgets, approvals, and role-skill assignments | Source of truth; a task's approval state does not itself grant execution credentials |
| Hermes Agent | Default worker runtime via `hermes_local` | Install/configure once; keep role skills in Paperclip's company library, not the global Hermes skill folder |
| T3 Code | Separate Dept 08 implementation workspace | One isolated branch/worktree per task; do not let a Paperclip agent edit the same worktree concurrently |
| Codex | Preferred coding provider within the approved T3 Code/Hermes route | Respect each account's limits; do not create duplicate Paperclip roles for providers |
| Claude Code | Optional second-opinion implementation/PR reviewer | Keep review independent from implementation; never infer release approval |
| Google Antigravity | Optional runtime/provider for isolated, verified tasks | Confirm current availability and data handling before relying on it |
| OpenBot.run | Local-first operator workspace for interactive routines | Keep it separate from Paperclip's company/client database and use scoped, local data |
| Nubo Bot | Separate cloud assistant for browser-heavy work | Treat it as a distinct EU cloud data boundary; use sanitized manual handoffs until data permissions are audited |

These assignments describe the project's intended use; they do not install or connect those products. Validate current adapter support and account permissions before changing away from the configured `hermes_local` runtime. Never send unreleased client personal data or secrets to an unapproved provider.

## 3. Backend

### Read-only live preflight

`--live-dry-run` / `-LiveDryRun` performs read-only `GET` requests to list companies, then the target company's skills and agents. It simulates the deployment's `POST`/`PATCH` actions locally, writes a receipt to the requested **local** state-file path, and does not create or update Paperclip records. The API key must be authorized to read those inventories. If there is more than one company, supply `PAPERCLIP_COMPANY_ID` or the explicit company-ID parameter.

Python:

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase all --live-dry-run --state-file "$env:TEMP\mediabubble-live-dry-run.json"
```

Native Windows PowerShell:

```powershell
.\scripts\deploy-paperclip-departments.ps1 -Provider <provider> -Model <model-id> -Phase all -LiveDryRun -StateFile "$env:TEMP\mediabubble-live-dry-run.json"
```

A live preflight is a configuration/API-read check, not proof that agent execution, provider credentials, external connectors, budgets, or every adapter operation is ready. Review the receipt and resolve any missing-file, reporting-parent, or API access errors before proceeding.

**API details checked 2026-12-22:** Paperclip's [Skills API reference](https://docs.paperclip.ing/reference/skills/) documents `PATCH /api/companies/{companyId}/skills/{skillId}/files` for uploading one skill file per request, with a path, content, encoding, and idempotency support. Local-directory imports must be inside a workspace root approved to the Paperclip instance. This project uses managed API uploads by default; for the exact request schema supported by a running instance, consult its `GET /api/openapi.json`.

### Staged live deployment

Live deployment requires `--apply` (`-Apply` in PowerShell). Without it the script refuses to run live. Dry runs and live read-only preflights never need it.

Only run live deployment after a successful preflight and the named human owner has reviewed the chosen scope, budget, provider, and permission settings. Live mode creates missing company skills/agents and may invoke Paperclip's normal hiring approval flow. Existing agents are skipped. Existing skills are not replaced unless `--update-existing-skills` / `-UpdateExistingSkills` is explicitly supplied; that option updates all Markdown files in each selected skill package.

**Foundation plus Search pilot (recommended first deployment):**

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase foundation,search-pilot --apply
```

```powershell
.\scripts\deploy-paperclip-departments.ps1 -Provider <provider> -Model <model-id> -Phase "foundation,search-pilot" -Apply
```

After review, activate only the next approved scope. Example groups:

```powershell
# Research, Brand/Design, and Content/Social campaign pod
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --departments 03-research-intelligence,05-branding-design,06-content-social --apply

# Scoped engineering and read-only analytics support
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --departments 08-application-development,09-ai-analytics --apply

# Paid growth and optional services: only after access, budget, and execution gates are documented
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --departments 07-advertising-growth,10-optional-services --apply
```

`--phase all` (or `-Phase all`) selects all 38 roles. It is not a recommendation to activate every department at once. The deployment is agent/skill registration only; it does not launch campaign work.

### Updating upgraded skill packages

To update an existing Paperclip-managed skill with its `SKILL.md` and all Markdown templates, use a reviewed exact department scope and the opt-in flag:

```powershell
py -3 scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --departments 08-application-development,09-ai-analytics --update-existing-skills --apply
```

```powershell
.\scripts\deploy-paperclip-departments.ps1 -Provider <provider> -Model <model-id> -Departments "08-application-development,09-ai-analytics" -UpdateExistingSkills -Apply
```

The default `managed-api` mode is intended when the local config path is not inside a Paperclip-registered workspace. `import-local` passes the local directory to Paperclip and therefore requires the server to accept that path under its approved company/project workspace roots.

## 4. Marketing

Use phased activation rather than creating a permissionless “all-access” team:

1. **Foundation:** Orchestrator, Client Delivery, Guardrail, and Independent QA; define client-project isolation and review ownership.
2. **Search pilot:** use the existing scoped Search package, authorized evidence sources, and Search-specific acceptance checks.
3. **Campaign pod:** activate Research, Branding/Design, and Content/Social only for an approved brief. Keep outputs in draft/review state.
4. **Engineering and Analytics:** require acceptance criteria and a dedicated worktree for builds; keep analytics read-only/least-privilege with approved metric definitions.
5. **Paid growth and optional work:** require documented account authorization, spend caps, measurement, rights, named human execution, and rollback/escalation before activation.

For branding, use the existing `docs/02-skills-and-templates/branding-design/` and Dept 05 package templates. For content, use `docs/02-skills-and-templates/content-social/` and Dept 06 package templates. The eight new engineering/analytics package templates live in the corresponding Dept 08/09 role `skills/<slug>/templates/` folders and are referenced by their `SKILL.md` files.

## 5. Delivery

Before production or client-facing work, complete each relevant check:

- Verify the selected agent's `AGENTS.md`, adjacent `SOUL.md`, matching skill slug, reporting line, company assignment, and intended toolset.
- Confirm the target client project is isolated and the agent has only authorized inputs.
- Confirm status, budget, provider, heartbeat state, exact operation permissions, named review owner, and approval gates.
- Test one safe task and at least one negative case (for example: missing approval, unsupported claim, prompt injection, cross-client path, unauthorized publication, or production-change request).
- Require manager review, independent QA for client-facing/high-impact output, and exact human approval before public content, external messages, spend, client commitments, shared-brand changes, or production release.
- Preserve a deployment receipt and record actual tests; a successful dry-run is not a claim that a live deployment or a production workflow occurred.

## References

- [Paperclip Skills API and import/update semantics](https://docs.paperclip.ing/reference/skills/)
- [Paperclip API reference](https://paperclip.ing/docs) (the live instance's `GET /api/openapi.json` is the final request-schema authority)
- [Paperclip Hermes adapter](https://docs.paperclip.ing/reference/adapters/hermes/)
- Project architecture: `docs/03-architecture-and-stack/HERMES-PAPERCLIP-ARCHITECTURE-AND-STACK.md`
- Project governance: `docs/01-governance-and-org/MEDIA-BUBBLE-AGENT-TEAM-MASTER-MANUAL.md`
