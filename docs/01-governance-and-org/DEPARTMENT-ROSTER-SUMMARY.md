# MediaBubble 10-Department Summary Report & 38-Agent Roster

**Baseline:** `departments` v1.0.0 (`INDEX.json` / `MANIFEST.json`)  
**Target Runtime:** Paperclip built-in `hermes_local` adapter (with T3 Code as the separate engineering workspace)  
**Total Scope:** 10 Departments · 38 Agent Roles (11 Managers/Directors, 25 Specialists, 1 Cross-Team Control, 1 Independent Reviewer)

---

## Executive Overview

MediaBubble's agent organization is structured as a staged, human-governed digital agency inside Paperclip. **Dorgham** remains the business owner and final human approver for client commitments, external messaging, public content, advertising spend, creator terms, brand-system changes, and production releases. Every role is configured for research, planning, drafting, analysis, and coordination—never autonomous external execution during the pilot.

### Activation Wave Summary

| Activation Wave | Departments / Roles | Count | Launch Gate |
|---|---|---:|---|
| **Wave 1 — Foundation** | Dept 01 (Agency Governance), Dept 02 (Client Delivery) | 4 | Confirm budgets, per-client workspaces, and `hermes_local` env check |
| **Wave 2 — Search Pilot** | Dept 04 (Search, SEO, AEO & GEO) | 6 | Run `SEARCH-TEST-CASES.md` and validate evidence/QA flow |
| **Wave 3 — Phase 2 Creative & Social** | Dept 03 (Research), Dept 05 (core Brand/Design), Dept 06 (Content & Social) | 12 | Scoped client campaign; keep publishing/community draft-only |
| **Wave 4 — Scoped App Dev & Shared AI/BI** | Dept 08 (core App Dev), Dept 09 (AI & Analytics) | 7 | Written acceptance criteria + isolated Git branch/worktree |
| **Wave 5 — Gated Future & On-Demand Pods** | Dept 07 (Advertising & Growth), Dept 10 (Optional Pods), plus on-demand Design/Dev roles | 9 | Client account permissions, spend caps, named human operators |

---

## Department-by-Department Breakdown

### 01. Agency Governance and Quality (`01-agency-governance`)
- **Mission:** Route agency work, maintain shared action boundaries, and provide independent quality review.
- **Functional Lead:** Studio Orchestrator
- **Reporting:** Studio Orchestrator reports to Dorgham; Independent QA Reviewer reports directly to Dorgham (outside the delivery chain); Brand & Compliance Guardrail is a cross-team control under Studio Orchestrator.
- **Activation:** Foundation.
- **Core Workflow:** Agency priorities → scoped routing to functional managers → dependency & blocker tracking → Guardrail check against supplied rules → Independent QA review for client-facing/high-risk work → status & escalations to Dorgham.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Studio Orchestrator | `studio-orchestrator` | manager | Dorgham (human owner) | foundation | `studio-orchestrator` |
| Brand & Compliance Guardrail Bot | `brand-compliance-guardrail` | cross-team control | Studio Orchestrator | foundation | `brand-compliance-guardrail` |
| Independent QA Reviewer | `independent-qa-reviewer` | independent reviewer | Dorgham (human owner) | foundation | `independent-qa-reviewer` |

---

### 02. Client Delivery (`02-client-delivery`)
- **Mission:** Own client intake, project scope, deadlines, coordination, and complete delivery.
- **Functional Lead:** Client Delivery Manager
- **Reporting:** Reports to Studio Orchestrator for agency operations; coordinates client scope and deadlines across all functional managers.
- **Activation:** Foundation.
- **Core Workflow:** Approved client intake → parent brief & milestone plan → linked department subtasks → scope/dependency tracking → final acceptance check → human-approved client handoff.
- **Boundaries:** Does not supervise department craft, set pricing, sign contracts, promise outcomes, or send external messages without separate authorization.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Client Delivery Manager | `client-delivery-manager` | manager | Studio Orchestrator | foundation | `client-delivery-manager` |

---

### 03. Research and Intelligence (`03-research-intelligence`)
- **Mission:** Provide cited audience, category, competitor, trend, and social-signal evidence for client decisions.
- **Functional Lead:** Research & Intelligence Manager
- **Reporting:** Specialists report to Research & Intelligence Manager; manager reports to Studio Orchestrator.
- **Activation:** Phase 2 (scoped campaign or recurring research need).
- **Core Workflow:** Client question → source & market plan → independent evidence gathering → source/date/confidence ledger → observation vs. hypothesis split → reusable evidence pack handed to Search, Brand, Content, Design, or Advertising.
- **Boundaries:** Owns category competitors and creative benchmarks—distinct from sampled organic SERP competitors owned by Search.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Research & Intelligence Manager | `research-intelligence-manager` | manager | Studio Orchestrator | phase-2 | `research-intelligence-manager` |
| Market & Competitor Research Bot | `market-competitor-research` | specialist | Research & Intelligence Manager | phase-2 | `market-competitor-research` |
| Social Listening & Trend Bot | `social-listening-trend` | specialist | Research & Intelligence Manager | phase-2 | `social-listening-trend` |

---

### 04. Search, SEO, AEO, and GEO (`04-search-seo-aeo-geo`)
- **Mission:** Audit organic visibility, technical readiness, answer-engine visibility, content gaps, and Search reporting.
- **Functional Lead:** Search Growth Manager
- **Reporting:** Functional reporting to Studio Orchestrator; Client Delivery controls client scope and deadlines. Client Reporting & Delivery Coordinator stays in Search during the pilot and transitions to Client Delivery only after recurring cross-department reporting is established.
- **Activation:** Existing Search pilot.
- **Core Workflow:** Approved Search scope → parallel Organic, Technical, AEO/GEO, and Content Gap audits → evidence-led priority backlog → manager synthesis → report assembly → Independent QA → human approval & delivery.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Search Growth Manager | `search-growth-manager` | manager | Studio Orchestrator (functional); Client Delivery (scope/deadlines) | search-pilot | `search-growth-manager` |
| Organic Search Auditor & Analyst | `organic-search-analyst` | specialist | Search Growth Manager | search-pilot | `organic-search-analyst` |
| Technical SEO & Site Readiness Auditor | `technical-search-specialist` | specialist | Search Growth Manager | search-pilot | `technical-search-specialist` |
| AEO/GEO Visibility Auditor | `ai-visibility-analyst` | specialist | Search Growth Manager | search-pilot | `ai-visibility-analyst` |
| Content Gap & On-Page Strategist | `search-content-strategist` | specialist | Search Growth Manager | search-pilot | `search-content-strategist` |
| Client Reporting & Delivery Coordinator | `client-reporting-delivery-coordinator` | specialist | Search Growth Manager (pilot) → Client Delivery Manager (shared) | search-pilot | `client-reporting-delivery-coordinator` |

---

### 05. Branding and Design (`05-branding-design`)
- **Mission:** Translate approved positioning into consistent brand systems, design direction, and product or campaign assets.
- **Functional Lead:** Creative & Brand Director
- **Reporting:** Creative & Brand Director reports to Studio Orchestrator; Brand Manager and Design Lead report to the Director; specialists report to their respective functional manager.
- **Activation:** Phase 2 (core roles) + On-demand (`product-ux-ui-design`, `motion-video-design`).
- **Core Workflow:** Approved brief & evidence → brand/message constraints → art direction & design specs → versioned asset work → Guardrail & Independent QA → client approval → packaged handoff.
- **Boundaries:** Produces art direction, tokens, prompts, wireframes, and motion specs; final asset production/exports require a human/contractor production operator unless separately authorized.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Creative & Brand Director | `creative-brand-director` | manager | Studio Orchestrator | phase-2 | `creative-brand-director` |
| Brand Manager | `brand-manager` | manager | Creative & Brand Director | phase-2 | `brand-manager` |
| Brand Systems Bot | `brand-systems` | specialist | Brand Manager | phase-2 | `brand-systems` |
| Design Lead | `design-lead` | manager | Creative & Brand Director | phase-2 | `design-lead` |
| Visual & Art Direction Bot | `visual-art-direction` | specialist | Design Lead | phase-2 | `visual-art-direction` |
| Product UX/UI Design Assistant | `product-ux-ui-design` | specialist | Design Lead | on-demand project work | `product-ux-ui-design` |
| Motion / Video Design Assistant | `motion-video-design` | specialist | Design Lead | on-demand | `motion-video-design` |

---

### 06. Content and Social (`06-content-social`)
- **Mission:** Turn approved objectives and evidence into platform-specific content plans, drafts, calendars, and community triage.
- **Functional Lead:** Content & Social Manager
- **Reporting:** Specialists report to Content & Social Manager; manager reports to Studio Orchestrator.
- **Activation:** Phase 2 (strictly draft-only and triage-only during pilot).
- **Core Workflow:** Approved audience & claims → platform strategy → copy/scripts + design handoff → calendar & UTM hygiene → Brand/Guardrail check → Independent QA → exact human approval → named human publishes/replies.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Content & Social Manager | `content-social-manager` | manager | Studio Orchestrator | phase-2 | `content-social-manager` |
| Content & Script Studio Bot | `content-script-studio` | specialist | Content & Social Manager | phase-2 | `content-script-studio` |
| Social Publishing & Calendar Bot | `social-publishing-calendar` | specialist | Content & Social Manager | phase-2; draft-only | `social-publishing-calendar` |
| Community & Care Bot | `community-care` | specialist | Content & Social Manager | phase-2; triage/drafts only | `community-care` |

---

### 07. Advertising and Growth (`07-advertising-growth`)
- **Mission:** Prepare paid media plans, creative experiments, measurement frameworks, and creator partnership proposals.
- **Functional Lead:** Advertising & Growth Manager
- **Reporting:** Specialists report to Advertising & Growth Manager; manager reports to Studio Orchestrator.
- **Activation:** Gated future (requires documented client account access, spend caps, measurement plan, and named human media buyer).
- **Core Workflow:** Approved objective → audience/claims evidence → campaign & test matrix → budget & measurement proposal → Brand/Content/Design alignment → Independent QA → exact human approval → named human executes → BI readout.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Advertising & Growth Manager | `advertising-growth-manager` | manager | Studio Orchestrator | gated-future | `advertising-growth-manager` |
| Paid Media & Ad Ops Bot | `paid-media-ad-ops` | specialist | Advertising & Growth Manager | gated-future; proposals only | `paid-media-ad-ops` |
| Creator & Partnerships Bot | `creator-partnerships` | specialist | Advertising & Growth Manager | on-demand; human outreach approval | `creator-partnerships` |

---

### 08. Application Development (`08-application-development`)
- **Mission:** Deliver scoped software and AI integrations through requirements, design, engineering, testing, and controlled release.
- **Functional Lead:** Product & Engineering Lead
- **Reporting:** Specialists report to Product & Engineering Lead; lead reports to Studio Orchestrator.
- **Activation:** Scoped project only (requires written acceptance criteria and isolated Git branch/worktree in T3 Code).
- **Core Workflow:** Approved brief → user stories & edge cases → UX states & architecture → isolated T3 Code implementation (Codex default, Claude optional second review) → automated/manual tests → Application QA → Independent review → human merge/release approval.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| Product & Engineering Lead | `product-engineering-lead` | manager | Studio Orchestrator | scoped project | `product-engineering-lead` |
| Product / Business Analyst | `product-business-analyst` | specialist | Product & Engineering Lead | scoped project | `product-business-analyst` |
| Application Developer | `application-developer` | specialist | Product & Engineering Lead | scoped project | `application-developer` |
| Application QA / Test Agent | `application-qa-test` | specialist | Product & Engineering Lead | scoped project | `application-qa-test` |
| DevOps / AI Integration Specialist | `devops-ai-integration` | specialist | Product & Engineering Lead | on-demand | `devops-ai-integration` |

---

### 09. AI Systems and Analytics (`09-ai-analytics`)
- **Mission:** Support internal agent reliability and client marketing measurement while keeping internal AI telemetry and client BI strictly separated.
- **Functional Lead:** AI & Analytics Manager
- **Reporting:** Specialists report to AI & Analytics Manager; manager reports to Studio Orchestrator.
- **Activation:** Shared support (read-only / least-privilege data access; propose-only for prompt/workflow changes).
- **Core Workflow:** Internal AI health or client measurement question → verify data scope → define methodology & freshness → reproducible analysis → manager review → Independent QA (for client-facing outputs) → project delivery.

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| AI & Analytics Manager | `ai-analytics-manager` | manager | Studio Orchestrator | shared support | `ai-analytics-manager` |
| AI Workflows & Prompt Ops Bot | `ai-workflows-prompt-ops` | specialist | AI & Analytics Manager | shared support; propose changes only | `ai-workflows-prompt-ops` |
| Attribution & BI Analyst Bot | `attribution-bi-analyst` | specialist | AI & Analytics Manager | shared support | `attribution-bi-analyst` |

---

### 10. Optional Client-Service Specialists (`10-optional-services`)
- **Mission:** Provide trigger-based CRO, lifecycle/CRM, and localization support when approved client scope requires it.
- **Functional Lead:** Studio Orchestrator (until recurring workload justifies a dedicated manager).
- **Reporting:** Report to Studio Orchestrator; coordinate scope/deadlines with Client Delivery.
- **Activation:** On-demand only (do not spin up persistent agents unless demand is recurring).

| Agent | Slug | Type | Reports To | Activation | Skill Slug |
|---|---|---|---|---|---|
| CRO & Web Ops Bot | `cro-web-ops` | specialist | Studio Orchestrator | on-demand | `cro-web-ops` |
| Lifecycle / CRM Bot | `lifecycle-crm` | specialist | Studio Orchestrator | on-demand | `lifecycle-crm` |
| Localization Bot | `localization` | specialist | Studio Orchestrator | on-demand | `localization` |

---

## Expansion Capabilities (Human-First Gaps Outside the 38-Agent Roster)

Per `EXPANSION-CAPABILITIES.md`, five operational capabilities are intentionally **not** staffed as AI agents yet and remain human/contractor-owned until recurring volume and access controls exist:
1. **Final static/video production & asset packaging** (Design Lead coordinates human/contractor)
2. **Live channel operator / media buyer** (Dorgham or named authorized operator)
3. **Marketing operations & tracking implementation** (tags, pixels, consent, live CRM settings)
4. **Qualified legal, privacy, or security review** (regulated claims, usage rights, contracts, PII)
5. **Business development & commercial ownership** (sales, pricing, contracts, renewals)
