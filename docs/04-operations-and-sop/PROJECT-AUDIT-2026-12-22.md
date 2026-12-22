# Project audit and client-service expansion plan

**Audit date:** 22 December 2026
**Repository:** `Bots-paperclip` (MediaBubble agent team)
**Method:** read-only repository review. No Paperclip, provider or other service was contacted, and no live deployment or preflight was run. Web reads were limited to public vendor documentation for the media-model shortlist.

> **Status update.** The findings below are the 22 December snapshot. Commits `5c726da0` and `1aea9475` on branch `bots-paperclip-deployer-fixes` have since closed several of them. Each finding carries a status line. Items marked **Open** are still open.

---

## 1. Executive summary

- **What it is:** a planning and configuration repository, not a running system. It defines 10 departments and 38 agent roles and provides scripts that would register them in Paperclip. Nothing in it proves that Paperclip, Hermes or any provider is connected.
- **Counts agree:** `INDEX.json`, the 10 `department.json` manifests, role folders and skills all list 38 roles.
- **Paperclip readiness: Needs fixes.** The offline dry run passes for all 38 roles. A live read-only preflight has not run, so nothing is verified against an instance. Several defects were fixed after the audit (section 4).
- **Expansion:** extend six existing roles and add one new AI Media Producer role. Start media work with one gateway, not several providers.

---

## 2. Project map

| Path | Role | Notes |
|---|---|---|
| `departments/` | Source of truth | `INDEX.json` → `department.json` → `roles/<slug>/{AGENTS,SOUL}.md` and `skills/<slug>/SKILL.md` |
| `scripts/deploy-paperclip-departments.py` / `.ps1` | Deployers | Offline dry run, live read-only preflight, live deployment |
| `scripts/install-hermes-toolkit.sh` | Hermes toolkit installer | Shared skills only |
| `tests/test_deployment_preflight.py` | Tests | Two tests against a fake local API |
| `docs/` | Governance, SOP, architecture | Four operations documents among them |
| `archive/` | Read-only history | Legacy packs and three ZIP snapshots |
| `manus-slides/`, `.manus/` | Generated deck and tool output | `.manus/` holds token-shaped values |

**Entry points:** the two deployers and the installer. The project has no server, bot, webhook, scheduler or MCP configuration.

**Data flow:** `INDEX.json` → department manifests → topological order (managers first) → create or find skill → upload each Markdown file → create agent with `hermes_local` configuration → write local receipt.

**Stack:** Markdown and JSON content; Python standard library; PowerShell and Bash.

**Documentation mismatches (at audit date)**
- The skills audit calls Depts 05, 06, 08 and 09 "thin" at 31–36 lines. They are now 47–91 lines.
- The master manual embeds only 19 of 38 current skills verbatim.
- The README and SOP folder trees omit `tests/`, `manus-slides/` and `.manus/`.
- The README quickstart passes the API key on the command line; the setup guide says to use environment variables.
- The org chart links to `agents/seo-aeo-geo/README.md`, which is now under `archive/` and the link is broken.

---

## 3. Architecture and inventory

All agents are **configured in files; not verified live.** All use `hermes_local` with `provider: auto`, timed heartbeats off and wake-on-demand on.

| Dept | Agent slugs | Tools | Activation |
|---|---|---|---|
| 01 Governance | `studio-orchestrator`, `brand-compliance-guardrail`, `independent-qa-reviewer` | file | foundation |
| 02 Client delivery | `client-delivery-manager` | file | foundation |
| 03 Research | `research-intelligence-manager`, `market-competitor-research`, `social-listening-trend` | file, web | phase-2 |
| 04 Search | `search-growth-manager`, `organic-search-analyst`, `technical-search-specialist`, `ai-visibility-analyst`, `search-content-strategist`, `client-reporting-delivery-coordinator` | file, web (reporting: file) | search-pilot |
| 05 Brand/design | `creative-brand-director`, `brand-manager`, `brand-systems`, `design-lead`, `visual-art-direction`, `product-ux-ui-design`, `motion-video-design` | file | phase-2 / on-demand |
| 06 Content | `content-social-manager`, `content-script-studio`, `social-publishing-calendar`, `community-care` | file, web (script: file) | phase-2 |
| 07 Growth | `advertising-growth-manager`, `paid-media-ad-ops`, `creator-partnerships` | file, web | gated / on-demand |
| 08 App dev | `product-engineering-lead`, `product-business-analyst`, `application-developer`, `application-qa-test`, `devops-ai-integration` | file, terminal (analyst: file) | scoped / on-demand |
| 09 Analytics | `ai-analytics-manager`, `ai-workflows-prompt-ops`, `attribution-bi-analyst` | file | shared-support |
| 10 Optional | `cro-web-ops`, `lifecycle-crm`, `localization` | file, web (lifecycle, localization: file) | on-demand |

**Other inventory**

| Item | Type | Status |
|---|---|---|
| Two deployers | Deployment | Configured; live path not run |
| Hermes toolkit installer | Installs shared skills | Configured; not run |
| Global operating rules | Rules | Embedded in all 38 `AGENTS.md` files |
| Output templates | Handoff templates | 19 in packages; 19 duplicates in `docs/`; match exactly |
| Archived smoke tests | 20 role tests + 4 negative | Written; no results recorded |
| Parent workspace `AGENTS.md` | Rules outside this repo | Conflicted with approval gates (M1, now addressed by a project-level file) |
| Proposed integrations | Firecrawl, Playwright, SEO tools, Canva/Figma, Notion, GitHub, Supabase, Meta | Proposed only |
| Proposed apps | n8n, Postiz, Buffer, Metricool, Langfuse, Metabase, 1Password, Tailscale | Proposed only |

---

## 4. Prioritized findings

### High

| # | Finding and evidence | Impact | Fix | Status |
|---|---|---|---|---|
| H1 | Sessions shared across roles (`persistSession: true`); the architecture doc warns this can leak one client into another | Client data crossover | Default off | **Fixed** (`5c726da0`) |
| H2 | Reruns may duplicate agents: lookup keys did not match what was sent | Duplicate agents | Match on `role` as well | **Partly fixed**; depends on the instance returning `role`; unverified |
| H3 | PowerShell sent malformed upload requests for skills with templates | Corrupt skills | Remove the nesting comma | **Fixed** (`5c726da0`); live path unverified |
| H4 | Failed uploads leave a skill without files; a rerun skips it | Empty skills look installed | Per-step receipt; documented recovery | **Partly fixed**; no automatic hash verification |
| H5 | 11 skill files had a byte-order mark and garbled characters | Garbled prompts | Re-encoded; originals backed up | **Fixed** (`5c726da0`) |
| H6 | `.manus/mcp-results/` holds files with token-shaped values; not git-ignored | Exposure if shared | Revoke, delete, ignore | **Open**: awaiting decision; excluded from commits |
| H7 | Project was untracked in git | No review or rollback trail | Track the project | **Fixed** (`1aea9475`), except `.manus/` and `manus-slides/` |

### Medium

| # | Finding and evidence | Fix | Status |
|---|---|---|---|
| M1 | Parent `AGENTS.md` allows sending on request and commits without asking; conflicts with project gates | Project-level `AGENTS.md` | **Fixed** (`1aea9475`) |
| M2 | With no flags the Python deployer ran live and auto-selected the only company | Require `--apply` / `-Apply` | **Fixed** (`1aea9475`) |
| M3 | A missing manager created an agent with no manager | Refuse to create it | **Fixed** (`5c726da0`) |
| M4 | A dry run without `--state-file` could overwrite the live receipt | Dated receipt paths | **Fixed** (`1aea9475`) |
| M5 | Search Growth Manager's reporting line was wrong in `AGENTS.md` and `SKILL.md` | Correct text | **Fixed** (`1aea9475`) |
| M6 | Reporting Coordinator could send after approval; global rules ban agent sending in the pilot | Draft-only in the pilot | **Fixed** (`1aea9475`) |
| M7 | 26 `AGENTS.md`/`SKILL.md` files pointed to a removed archive path | Keep slug, remove path | **Fixed** (`1aea9475`) |
| M8 | Windows PowerShell 5.1 misreads UTF-8 | Require 7.2; explicit UTF-8 | **Fixed** (`5c726da0`) |
| M9 | Two roles have terminal access without a sandbox; boundaries rely on prompts | Sandbox or remove | **Open** |
| M10 | No retries, per-run cost cap or pinned provider (`provider: auto`) | Pin provider and model; set budgets | **Open** |
| M11 | Two-revision stop rule missing from 22 skills, including both review roles | Move to global rules | **Fixed** (`1aea9475`) |
| M12 | Installer uses `curl … | bash`; docs cite a different domain; install and audit failures are ignored | Confirm domain, pin versions, stop on failure | **Open** |
| M13 | Hermes guide recommends a "Cloudflare/WAF bypass" scraper; the technical SEO skill forbids bypassing controls | Remove or restrict | **Open** |

### Low

- Template headers differ: `approval_owner` versus `approver`; four evidence field names; no `executor` field, which the global rules require.
- The deployer assigns one skill per role and ignores shared skills in the manifest.
- Eleven templates exist in two places and can drift.
- Tests cover neither PowerShell nor live creation nor partial failure.
- README quickstart uses `/tmp` paths, which do not resolve on Windows.

---

## 5. Quick wins vs. refactor

**Quick wins (low effort, low risk)** — all completed except where noted
1. Decide on `.manus/` (H6) and git-ignore it. *Open; `.manus/` is excluded from commits.*
2. Correct reporting and sending text (M5, M6, M7). *Done.*
3. Add a project `AGENTS.md` (M1). *Done.*
4. Add an explicit `--apply` flag (M2). *Done.*
5. Route dry-run receipts to dated files (M4). *Done.*
6. Move the revision limit into global rules (M11). *Done.*

**Refactor (medium effort)**
1. Verify file hashes after upload and resume safely (H4).
2. Match agents on a stable key confirmed against the live schema (H2).
3. Pin provider and model; add budgets and retries (M10).
4. Sandbox the terminal roles (M9).
5. Expand tests to cover live creation and partial failure.
6. Generate manuals and templates from one source.

---

## 6. Service expansion proposal

**Internal operations** are the team's own governance, prompt evaluation and cost tracking. **Client services** below are proposals; the repository holds no delivered client work.

| Area | Already covered | Gap |
|---|---|---|
| A. Ideas | Intake, research, creative direction | Structured ideation, scoring, experiments |
| B. Apps | Requirements, UX, build, QA, integration plans | Architecture record, support runbook |
| C. Websites | Brand, UX, SEO, copy, QA, CRO | Single workflow, sitemap template, handoff pack |
| D. Image/video | Art direction, prompts, motion specs, scripts | Generation, asset log, production owner |

**Proposed roles**

| Role | Dept / reports to | New or extension | Priority / phase |
|---|---|---|---|
| R1 Product / Business Analyst (+ idea development) | 08 / Product & Engineering Lead | Extension | High / 1 |
| R2 Product & Engineering Lead (+ website and support) | 08 / Studio Orchestrator | Extension | High / 2 |
| R3 Product UX/UI Design (+ information architecture) | 05 / Design Lead | Extension | High / 2 |
| R4 Application QA (+ web launch checks) | 08 / Product & Engineering Lead | Extension | Medium / 2 |
| R5 Visual & Art Direction (+ image briefs) | 05 / Design Lead | Extension | High / 3 |
| R6 Motion / Video Design (+ video briefs) | 05 / Design Lead | Extension | Medium / 3 |
| R7 AI Media Producer | 05 / Design Lead | **New** | High / 3 |

**Per role**
- **R1:** options, scoring, assumptions, experiments. Does not approve ideas or commit to clients.
- **R2:** delivery plan, architecture record, runbook. Does not self-release.
- **R3:** sitemap, flows, states. No coding.
- **R4:** accessibility, SEO and analytics checks. Does not test its own build.
- **R5:** image briefs with rights notes. No generation.
- **R6:** storyboards and audio plans.
- **R7:** runs approved jobs and logs source, model, cost and rights for each asset. No publishing or self-review.

**Boundaries for all roles:** one client per project, folder and session; no secrets in prompts; written rights for references, faces and voices; exact human approval to spend, publish or release.

**Phases:** Improvements (H1–H7, then R1) → Settings (client projects, owners, budgets, model choice) → Backend (R2, R3, then the media gateway) → Marketing (one internal and one client pilot per service) → Delivery (handoff packs, QA evidence, support terms).

**Start R7 as a human operator** using the templates, as `EXPANSION-CAPABILITIES.md` already recommends. Defer avatars and voice cloning, automatic publishing, agent-run ad spend and unattended releases.

---

## 7. Generative model and integration shortlist

**In the repository:** ComfyUI, "Flux" and "Nano-Banana" appear as examples in the Dept 05 template; HyperFrames in the motion template and installer; Fal, Replicate and Canva/Figma in the architecture doc. All are proposed. No provider, SDK, key or MCP is configured.

**Retired; avoid planning around them**
- Google Imagen 4: shutdown 17 August 2026.
- Gemini API Veo 3.1 previews: shut down 22 October 2026.
- OpenAI Sora 2 and its Videos API: shut down 24 September 2026.
- OpenAI GPT Image 1: shutdown 23 October 2026.

**Recommended start: one gateway, Runway API.** Official Node and Python SDKs; hosts models from several vendors; new accounts start at $100 monthly spend.

| Model (Runway ID) | Best for | Key facts | List price |
|---|---|---|---|
| `nano_banana_3` (Google) | Product images | Up to 14 references; invisible SynthID watermark | Google direct ≈ $0.034 at 1K; gateway price not captured |
| `gpt_image_2_6_sunburst` (OpenAI) | Precise edits | Masks; transparent backgrounds; text placement still weak | Gateway price not captured |
| `gen4.5` (Runway) | Drafts | 2-second minimum | $0.12/s |
| `kling3.0_pro` (Kling) | Final short clips | 1080p, 3–15 s, optional audio | $0.12/s; $0.17/s with audio |
| `aleph2` (Runway) | Editing footage | Video-to-video | $0.28/s; $0.56 minimum |

Runway output links expire within 24–48 hours; copy files to your own storage.

**Alternatives**

| Candidate | Route | Choose when | Caution |
|---|---|---|---|
| FLUX 3.1 Image | BFL API or official MCP | Brand colours, 4K product work | Image links expire in 10 minutes |
| `gemini-omni-1.2-flash` | Gemini API | Low-cost short video | 1080p and 4K are upscaled; free-tier data is used to improve products |
| `veo-3.1-generate-001` | Google Cloud | Controlled 4–8 s clips up to 4K | Google's page contradicts itself on audio |
| HeyGen Avatar 6 | Official API | Talking-head video | Requires the person's consent; about $6/min at 1080p |
| Seedance 2.5/2.6 | BytePlus or Runway | Multi-reference scenes | Real human faces blocked without verification |
| MiniMax-H3 | MiniMax API | Later comparison | API format not confirmed |
| Higgsfield | API, or MCP on its own account | Creative operator use | Keep separate from client integrations |

**Comparison (judgement, not vendor fact)**

| Need | First choice | Effort | Cost visibility | Rights and privacy |
|---|---|---|---|---|
| Product images | Nano Banana 3 | Low via gateway | High | Gateway terms unverified |
| Precise edits | GPT-Image-2.6 Sunburst | Low | Medium | Unverified |
| Drafts | Gen-4.5 | Low | High | Unverified |
| Final clips | Kling 3.0 Pro | Low | High | Unverified |
| Avatars | HeyGen, later | Medium | High | Highest consent risk |

**Unverified; validate before selecting:** commercial-use rights, output ownership, training on gateway inputs, data location, quality on your briefs, and Runway webhooks. Several details came from summarized pages rather than verbatim text.

**Implementation requirements**
- Environment variable names are proposals; confirm against each SDK.
- Submit, save the task ID, poll with backoff, download, checksum, store under `client/project/asset/version`.
- Set a timeout and maximum retries per job. Never resubmit a paid job without checking its status.
- Log prompt, model, sources, cost and approver.
- Safeguards: cleared sources, likeness and voice consent, claim review, human creative approval, then a separate approval to publish.

**Sources (accessed 22 December 2026)**
- OpenAI: [image guide](https://developers.openai.com/api/docs/guides/image-generation), [deprecations](https://developers.openai.com/api/docs/deprecations)
- Google: [images](https://ai.google.dev/gemini-api/docs/image-generation), [video](https://ai.google.dev/gemini-api/docs/video), [pricing](https://ai.google.dev/gemini-api/docs/pricing), [deprecations](https://ai.google.dev/gemini-api/docs/deprecations), [Veo 3.1](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate)
- Runway: [models](https://docs.dev.runwayml.com/guides/models/), [pricing](https://docs.dev.runwayml.com/guides/pricing/), [tiers](https://docs.dev.runwayml.com/usage/tiers/), [outputs](https://docs.dev.runwayml.com/assets/outputs/)
- BFL: [release notes](https://docs.bfl.ai/release-notes), [integration guidelines](https://docs.bfl.ml/api_integration/integration_guidelines.md), [MCP](https://docs.bfl.ml/api_integration/mcp_integration.md)
- Summaries only: [Kling](https://kling.ai/document-api/guides/capability-map/video.md), [Seedance](https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api), [MiniMax](https://platform.minimax.io/docs/faq/models), [HeyGen consent](https://developers.heygen.com/docs/avatar-consent), [HeyGen pricing](https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained), [Higgsfield](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp)

---

## 8. Paperclip readiness and pre-deployment checklist

**Verdict at audit date: Needs fixes.** Offline checks pass; live behaviour is unverified.

| Mode | What it does | Evidence |
|---|---|---|
| Offline dry run | Checks files and order; simulates writes | 38/38 with unique slugs and complete receipt; unit tests 2/2 (after fixes) |
| Live read-only preflight | Reads companies, skills and agents; simulates writes | **Not run.** No instance contacted |
| Live deployment | Creates skills and agents | **Never run** |

**What the scripts create:** missing company skills and their Markdown files; missing agents with reporting links, instructions, skill reference, toolsets, timed heartbeats off.
**What they skip:** agents they recognize; existing skills unless told to update.
**What they never change:** an existing agent's instructions, tools or manager; deleted skill files.
**Left for humans:** departments, client projects, budgets, permissions, connectors, providers, approvals.

**Assumptions to confirm against the live API schema:** allowed `role` and icon values; how `urlKey` is formed; tools format; whether a manager awaiting approval can be a parent; the skill-file upload format. Paperclip's public documentation was not checked.

| Item | Status | Requirement or evidence | Where to verify | Why it matters | Next safe action |
|---|---|---|---|---|---|
| **Instance and access** | | | | | |
| Instance running and version known | Not verified | Running private instance | Paperclip admin screen | Everything depends on it | Owner starts it privately |
| Company ID correct | Not verified | Company ID | Company settings | Wrong target | Record it |
| Private network, TLS | Not verified | Loopback or Tailscale | Network owner | Key exposure | Confirm |
| Scoped API key | Not verified | Read-authorized key | Key settings | Least privilege | Create a read-only key first, if supported |
| **Configuration and reporting** | | | | | |
| 10 departments, 38 roles | Pass (offline) | `INDEX.json`, manifests | Repository | Correct roster | None |
| Reporting lines resolve | Pass (offline) | Dry run | Repository | Correct hierarchy | None |
| Prompts agree with reporting lines | Pass (fixed) | M5 | `AGENTS.md`, `SKILL.md` | Conflicting instructions | None |
| Safe rerun without duplicates | Blocked | H2 partly fixed | Live schema | Duplicates | Verify on instance |
| **Skills, templates, uploads** | | | | | |
| All skill files present | Pass (offline) | 57 Markdown files | Skill folders | Complete uploads | None |
| Clean encoding | Pass (offline) | H5 fixed | Repository | Garbled prompts | None |
| Python multi-file upload | Pass (mock) | Unit test | Test file | Templates included | Verify live |
| PowerShell upload | Pass (parser only) | H3 fixed | `.ps1` | Corrupt skills | Prefer Python until live-tested |
| **Runtime and permissions** | | | | | |
| Hermes runs on host | Not verified | Adapter environment check | Paperclip adapter screen | Agents cannot run | Test with a harmless task |
| Provider and model pinned | Blocked | M10 | Deployer arguments | Cost and data control | Choose one |
| Least-privilege tools | Blocked | M9 | Role configuration | Broad shell access | Sandbox or remove |
| Hermes write approval on | Not verified | `~/.hermes/config.yaml` | Host owner | Memory leakage | Host owner checks |
| **Client isolation and data** | | | | | |
| Sessions isolated | Pass (offline) | H1 fixed | Deployer code | Client crossover | Test with two clients |
| Client projects and folders | Not verified | Paperclip project records | Paperclip Projects | Isolation | Create one test client |
| Approved data sources | Not verified | Project brief | Client Delivery | Authorization | Record them |
| **Owners, budgets, gates** | | | | | |
| Final approver named | Pass (docs) | Dorgham named | Master manual | Accountability | Name a backup |
| Budgets set | Not verified | Paperclip budget settings | Paperclip | Runaway cost | Owner sets caps |
| Pilot draft-only | Pass (fixed) | M6 | Reporting Coordinator | Unapproved sending | None |
| Timed heartbeats off | Pass (config) | Payload | Deployer | No unattended loops | Verify after creation |
| **Checks, rollout, rollback, monitoring** | | | | | |
| Offline checks after fixes | Pass | 38/38 dry run; 2/2 tests; parser clean | This audit | Catches regressions | Re-run before any live step |
| Live-without-apply refused | Pass (offline) | Exit code 2, no receipt | Deployer | Prevents accidental live runs | None |
| Live read-only preflight | Not verified | Read access | Paperclip | Confirms access | Needs explicit approval |
| Request schema check | Not verified | `/api/openapi.json` | Instance | Avoid rejected creates | Compare before live |
| Pilot of 1–2 agents | Not verified | Paperclip | Paperclip | Limits damage | Do before wider rollout |
| Smoke and negative tests | Not verified | `SMOKE-TESTS.md` | Archive | Proves boundaries | Run with mock data |
| Rollback steps | Blocked | None written | Documentation | Recovery | Write remove and disable steps |
| Monitoring and cost alerts | Not verified | Provider and Paperclip consoles | Owner | Early warning | Name an owner |
| Media provider setup | Not applicable | Phase 3 | Out of first scope | Defer | None |
| Secret hygiene | Blocked | H6 | Repository | Exposure | Decide on `.manus/` |

---

## 9. Reusable templates

The copy-ready agent-role and skill templates from the audit brief are not saved in this document. They are kept in the audit conversation. The handoff header used across the packages is:

```yaml
handoff:
  client_project: "[Client — Project]"
  deliverable_id: "[ABC-001]"
  version: "v0.1"
  owner: "[role-slug]"
  next_owner: "[role-slug]"
  status: "draft"   # draft | proposed | in_review | needs_changes | approved | executed | blocked
  evidence_source_ref: "[source and date]"
  approver: "[named human]"
  approval_required: true
  executor: "[named human or none]"
```

---

## 10. Uncertainties and decisions needed

**Not fully read at audit date**
- `archive/zips/*.zip`: listed only.
- `archive/legacy-agent-packs/`: `SMOKE-TESTS.md` read; other files compared by hash or summary.
- Master manual: opening sections read; the rest compared by script.
- Most role `AGENTS.md` files and all 38 `SOUL.md` files: checked by script or search, not read line by line. All 38 `SKILL.md` files were reviewed.
- `manus-slides/`: five slides read.
- `.manus/`: structure only, deliberately without values.

**Unknown**
- Whether Paperclip, Hermes or any provider works.
- Paperclip's exact API rules.
- Whether the `.manus/` tokens are still valid.
- Whether the PowerShell deployer behaves correctly live. It parses; it has not run.

**Decisions still needed**
1. **`.manus/` (H6):** revoke the session and delete the files, or keep them?
2. **Target:** which Paperclip instance and company?
3. **Isolation:** one agent per client, or shared agents with sessions off?
4. **Provider and budget:** which model provider, and what monthly cap?
5. **Approver:** who approves when the owner is unavailable?
6. **Media:** is one gateway acceptable, subject to a terms review?
7. **Human media operator:** who runs R7 in the pilot?
