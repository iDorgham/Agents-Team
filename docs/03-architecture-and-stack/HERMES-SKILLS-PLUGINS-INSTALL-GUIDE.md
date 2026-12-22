# Hermes Agent: Recommended Skills, Plugins & MCP Installation Guide

**Golden Rule (Read First):**
> **Never** copy MediaBubble's 38 role skills (`departments/*/skills/*`) into Hermes's global `~/.hermes/skills/` directory. Paperclip's `hermes_local` adapter surfaces `~/.hermes/skills/` as read-only global skills across *every* agent. Keep the 38 role skills strictly in **Paperclip's Company Skills Library** (deployed via `scripts/deploy-paperclip-departments.py`), and install **only shared capability/tool skills, plugins, and MCP servers** in Hermes Agent.

---

## 1. Hermes Bundled Skills (Already Included — What to Keep Active)

Hermes ships with a built-in catalog in `~/.hermes/skills/`. Keep these enabled for MediaBubble:
- **Research & Evidence:** `research/grounded-citations`, `research/competitor-news-monitor`, `web/blocked-page-recovery`, `media/youtube-content`
- **Editorial & Creative:** `creative/humanizer` (strips AI tells from copy), `creative/baoyu-infographic`, `creative/popular-web-designs`, `creative/claude-design`, `creative/architecture-diagram`
- **Client Deliverables & Ops:** `productivity/microsoft-office`, `productivity/pdf`, `productivity/document-to-action-items`, `productivity/meeting-action-items`, `productivity/weekly-review-planning`, `note-taking/obsidian`
- **Engineering & QA:** `autonomous-ai-agents/codex`, `autonomous-ai-agents/claude-code`, `software-development/github`, `software-development/dogfood`, `software-development/test-driven-development`, `software-development/requesting-code-review`, `software-development/systematic-debugging`

*(Optional cleanup: You can remove unused `apple/*` skills on a Linux Proxmox VM or Windows host.)*

---

## 2. Official Hermes Optional Skills to Install

Run `bash scripts/install-hermes-toolkit.sh <profile>` (`core`, `research`, `creative`, `dev`, or `all`), or install selectively:

### Tier A — Core Agency Infrastructure (Install on Day 1)
| Skill Identifier | Purpose for MediaBubble | Primary Departments |
|---|---|---|
| `official/communication/one-three-one-rule` | Forces crisp 1-problem / 3-options / 1-recommendation decision briefs for Dorgham | Dept 01, 02, All Managers |
| `official/productivity/google-workspace` | Read/write Docs, Sheets, Drive, Gmail drafts via `gws` CLI | Dept 02, 04, 06, 09 |
| `official/finance/pptx-author` | Headless PowerPoint deck generation (`python-pptx`) for client pitch & audit decks | Dept 02, 04, 05, 07 |
| `official/finance/excel-author` | Auditable Excel workbooks (`openpyxl`) for SEO backlogs, pacing tables, BI scorecards | Dept 04, 07, 09 |
| `official/productivity/live-dashboard` | Self-updating HTML executive & client KPI dashboards | Dept 04, 07, 09 |
| `official/mcp/mcporter` | List, authenticate, and invoke MCP servers cleanly from Hermes | All Departments |
| `official/security/1password` | Runtime secret injection via `op` CLI—zero plaintext secrets in prompts | Dept 01, 08, 09 |

### Tier B — Research, SEO, AEO/GEO & Social Listening (Install for Wave 2)
| Skill Identifier | Purpose for MediaBubble | Primary Departments |
|---|---|---|
| `official/research/parallel-cli` | Fast agent-native web search, deep research, and entity enrichment | Dept 03, 04 |
| `official/research/domain-intel` | Passive DNS, SSL, WHOIS, and subdomain recon for Technical SEO | Dept 04 |
| `official/research/blogwatcher` | Monitor competitor blogs & industry RSS feeds with watermark dedup | Dept 03, 04, 06 |
| `official/research/rss-feeds` | Discover and parse RSS/Atom/JSON feeds | Dept 03, 06 |
| `official/research/llm-wiki` | Interlinked Markdown knowledge base for agency SOPs & industry playbooks | Dept 03, 09 |
| `official/research/qmd` | Fast hybrid local search across briefs, transcripts, and project docs | Dept 02, 03, 09 |
| `official/social-media/reddit-reading` | No-browser Reddit thread/subreddit reading for audience voice & objections | Dept 03, 06 |

### Tier C — Branding, Design, Video & Social Creative (Install for Wave 3)
| Skill Identifier | Purpose for MediaBubble | Primary Departments |
|---|---|---|
| `official/creative/design-md` | Author, validate, and export structured `DESIGN.md` design-token specs | Dept 05 (`brand-systems`, `design-lead`) |
| `official/creative/social-media-content-calendar` | Multi-platform campaign calendar & brief-to-post workflows | Dept 06 (`content-social-manager`, `social-publishing-calendar`) |
| `official/creative/creative-ideation` | Structured creative ideation frameworks for hooks, campaigns, and concepts | Dept 05, 06, 07 |
| `official/creative/hyperframes` | Render MP4/WebM motion graphics & kinetic typography from HTML compositions | Dept 05 (`motion-video-design`) |
| `official/creative/brag` | Generate product/campaign launch videos from a project or URL via HyperFrames | Dept 05, 06 |
| `official/creative/impeccable` | High-craft frontend UI design guidance | Dept 05 (`product-ux-ui-design`), Dept 08 |
| `official/creative/auteur` | Cinematic, award-caliber landing page design & build | Dept 05, 08 |
| `official/creative/sketch` | Fast throwaway HTML mockups (2–3 visual variants for client comparison) | Dept 05 (`visual-art-direction`, `design-lead`) |
| `official/creative/excalidraw` | Hand-drawn architecture, user-flow, and funnel diagrams | Dept 05, 08 |
| `official/creative/baoyu-article-illustrator` | Palette-consistent editorial & blog illustrations | Dept 05, 06 |
| `official/creative/comfyui` | Drive local/remote ComfyUI diffusion workflows for clean source artwork | Dept 05 (`visual-art-direction`) |

### Tier D — App Dev, Multi-Agent & QA (Install for Wave 4)
| Skill Identifier | Purpose for MediaBubble | Primary Departments |
|---|---|---|
| `official/autonomous-ai-agents/opencode` | Delegate scoped coding tasks to OpenCode CLI | Dept 08 |
| `official/autonomous-ai-agents/antigravity-cli` | Operate Google Antigravity CLI (`agy`) | Dept 08 |
| `official/autonomous-ai-agents/dynamic-workflow` | Plan-in-code fan-outs & adversarial verification waves | Dept 01, 08, 09 |
| `official/software-development/hermes-agent-skill-authoring` | Properly author & lint new `SKILL.md` files | Dept 09 (`ai-workflows-prompt-ops`) |
| `official/software-development/subagent-driven-development` | Two-stage reviewed subagent execution | Dept 08 |
| `official/dogfood/adversarial-ux-test` | Hostile-user UX QA to catch conversion & usability bugs | Dept 08, 10 (`cro-web-ops`) |
| `official/web-development/scrollcraft` | Scroll-driven campaign landing pages | Dept 05, 08 |
| `official/web-development/publish-site` | Versioned staging deploys (Cloudflare/Netlify/GitHub Pages) | Dept 08 |
| `official/devops/watchers` | Poll JSON APIs/RSS/GitHub with deduplication | Dept 04, 08, 09 |

---

## 3. Recommended Hermes Marketplace Plugins

Install reviewed plugins from the official Hermes documentation (`https://hermes-agent.nousresearch.com/docs/`):
1. **OpenShell Plugin (Official):** Adds credential masking, sandboxing, and dynamic policy enforcement—critical for multi-client agency security.
2. **Claude Subscription Routing (`claude-subscription-directsdk`):** Lets Hermes route to your existing Claude subscription when desired without double-paying API credits.
3. **Hermes Local Knowledge / Memory Wiki:** Indexes internal agency SOPs, brand templates, and runbooks locally. *(Keep client-specific files strictly out of global memory!)*
4. **Advanced Cron (`advanced-cron`) — Post-Pilot Only:** Keep disabled during the pilot; enable later for approved recurring Search Presence Monitors or competitor news digests.

---

## 4. Recommended MCP Servers for Hermes (`~/.hermes/config.yaml`)

Connect MCP servers in **read-only / draft-only** mode first, matching your active department wave:
- **Wave 1–2 (Search & Research):** `firecrawl` (clean web/SERP extraction), `playwright` (live page rendering & technical SEO screenshots), `semrush` or `ahrefs` (SEO/backlink estimates with provider/date attribution).
- **Wave 3 (Brand, Design & Content):** `canva` or `figma` (design systems & template autofill), `notion` / `google-workspace` (client briefs & calendars).
- **Wave 4 (App Dev & Analytics):** `github` (PRs/issues for Dept 08), `supabase` / `postgres` (read-only BI queries for Dept 09).
- **Wave 5 (Gated Advertising):** `meta-marketing` & `meta-creators` (read-only pacing/creator research; **zero write/spend permissions** during pilot).

---

## 5. Mandatory Hermes Governance Hardening (`~/.hermes/config.yaml`)

Add these settings before running Paperclip agents so Hermes's self-learning loop never silently rewrites shared skills or mixes client memories:
```yaml
skills:
  write_approval: true       # Stages any agent skill edit under ~/.hermes/pending/skills/ for human diff review
  guard_agent_created: true  # Scans agent-created skills for unsafe patterns
  index_desc_limit: 160      # Improves skill-routing accuracy in system prompt index

memory:
  write_approval: true       # Prevents client-specific facts from leaking into global Hermes memory
```
After installing skills, lock critical skills with `hermes curator lock <skill>` and run `hermes skills audit`.
