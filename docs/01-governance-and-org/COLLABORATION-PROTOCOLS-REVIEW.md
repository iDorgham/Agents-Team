# Inter-Department Collaboration Protocols & Workflow Review

**Reviewed Sources:**
- `departments/README.md`
- `departments/GLOBAL-OPERATING-RULES.md`
- `MEDIA-BUBBLE-AGENT-TEAM-MASTER-MANUAL.md`
- `MEDIA-BUBBLE-ORG-CHART.md`
- `agents/hermes-roster/README.md` & `MANIFEST.json`
- `agents/seo-aeo-geo/README.md`

---

## 1. What Works Well in the Current Collaboration Model

1. **Clear Separation of Concerns (Matrix Discipline):**
   - **Studio Orchestrator** owns agency-wide routing, cross-department priority conflicts, and escalations—without micromanaging craft.
   - **Functional Department Managers** own craft quality, feasibility, and specialist task delegation.
   - **Client Delivery Manager** owns the parent client brief, milestones, deadlines, and complete delivery readiness.
2. **Standardized Handoff Contract:**
   - Every Paperclip task handoff must carry 12 explicit fields: client/project, accountable owner, next accepting owner, deliverable version, source/evidence, assumptions, scope/exclusions, dependencies, due condition, acceptance criteria, approval owner/executor, and status (`draft`, `proposed`, `in review`, `needs changes`, `approved`, `executed`, `blocked`).
3. **Evidence Reuse Over Re-Research:**
   - Research & Intelligence (category/audience/creative) and Search (sampled organic SERP/technical/AEO-GEO) produce versioned **evidence & approved-claims packets** that Brand, Content, Design, and Advertising cite downstream.
4. **Distinct, Non-Overlapping Review Gates:**
   - Department Manager (craft) → Brand & Compliance Guardrail (supplied rules) → Application QA (technical acceptance) → Independent QA Reviewer (final evidence/acceptance check outside the delivery chain) → Dorgham / Qualified Human (final approval & pilot execution).
5. **Client Data Isolation & Prompt-Injection Defense:**
   - Separate Paperclip projects and work folders per client; all external web/client files treated as untrusted data.

---

## 2. Critical Contradictions & Gaps Identified Across the READMEs

During the audit of all `README.md` and manifest files, **five concrete inconsistencies** were found that will cause confusion during live Paperclip setup if not reconciled:

### Conflict A: Search Growth Manager Reporting Line
- **Older source (`agents/seo-aeo-geo/README.md` L12, L22 & `agents/hermes-roster/MANIFEST.json` L17):** Reports to **`Client Delivery Manager`**.
- **Newer source (`departments/README.md` L23, `MASTER-MANUAL.md` L23, `04-search-seo-aeo-geo/department.json`):** Reports functionally to **`Studio Orchestrator`**, while Client Delivery coordinates client scope and deadlines.
- **Resolution:** Adopt the newer rule (**`Studio Orchestrator`** as `reportsTo` in Paperclip) so Search follows the exact same matrix model as all other functional departments. Update `MANIFEST.json` and `agents/seo-aeo-geo/README.md` to match.

### Conflict B: Independent QA Reviewer Reporting Line
- **Older source (`agents/seo-aeo-geo/README.md` L19):** Shows `Independent QA Reviewer` nested under `Studio Orchestrator`.
- **Newer source (`MASTER-MANUAL.md` L42, `01-agency-governance/department.json`):** `Independent QA Reviewer` reports **directly to Dorgham** (outside the delivery chain).
- **Resolution:** Keep `reportsTo: null` (direct to Dorgham/Board) in Paperclip. This preserves true audit independence.

### Conflict C: Pilot Execution Authority for Client Reporting Coordinator
- **Older source (`agents/seo-aeo-geo/README.md` L73, L77):** Allows Reporting Coordinator to send the report through an authorized connected channel after approval.
- **Newer source (`GLOBAL-OPERATING-RULES.md` L6–7, `departments/README.md` L22):** Strictly forbids agent external execution during the pilot—**a named human executes**.
- **Resolution:** Enforce `GLOBAL-OPERATING-RULES.md` (draft-only delivery packet during pilot). Record any future delegated sending as a separate signed authorization with rollback/audit rules.

### Conflict D: Missing SLA / Escalation Timeout & Deadlock Protocol
- The READMEs specify *who* escalates and *what* triggers escalation, but do not define:
  - Maximum review turnaround before a blocked task escalates to Studio Orchestrator.
  - Maximum revision loops between Specialist ↔ Guardrail/QA before escalating to Dorgham (prevents infinite token-burning agent ping-pong!).
- **Recommended Addition:** Add a **2-Loop Cap Rule**—if a deliverable receives `needs changes` twice from Guardrail or Independent QA, automatically escalate to the Department Manager + Dorgham rather than running a third autonomous loop.

### Conflict E: Missing Cross-Runtime Handoff Protocol (Paperclip ↔ T3 Code ↔ Nubo Bot)
- The READMEs state that T3 Code and Nubo Bot stay separate from Paperclip, and forbid concurrent edits to the same worktree, **but** there is no structured handoff schema for moving a spec from Paperclip (Hermes) → T3 Code (Codex/Claude) → Application QA → Paperclip ticket closure, or from Paperclip → Nubo Bot (cloud browser/app tasks).
- **Recommended Addition:** Standardize a `HANDOFF-PACKET.md` artifact (with Git commit SHA / PR URL for T3 Code, and sanitized non-PII brief for Nubo Bot).

---

## 3. Core Cross-Department Communication Workflows

### Workflow 1: Full-Funnel Marketing Campaign
```text
Client Intake (Client Delivery Manager)
  ├──► Research & Intelligence (Category/Audience Evidence Pack)
  ├──► Search / SEO-AEO-GEO (Organic/SERP Evidence Pack, if in scope)
  │       ▼
  ├──► Content & Social Manager (Channel Strategy + Calendar + Scripts)
  │       ├──► Brand Manager + Design Lead (Brand Rules + Art/Motion Specs)
  │       └──► Human Production Operator (Final Static/Video Exports)
  │       ▼
  ├──► Advertising & Growth Manager (Paid Matrix + Creator Shortlist, if gated-in)
  │       ▼
  ├──► Brand & Compliance Guardrail (Supplied-Rule Check)
  ├──► Independent QA Reviewer (Final Version Audit — max 2 loops)
  │       ▼
  ├──► Dorgham (Exact Approval of Final Artifact, Destination, Budget, Timing)
  ├──► Named Human Executor (Publishes / Launches / Sends)
  │       ▼
  └──► Attribution & BI Analyst (Post-Launch Scorecard → Next Cycle)
```

### Workflow 2: Application / Microsite Build (Paperclip ↔ T3 Code)
```text
Client Request (Client Delivery) → Product & Engineering Lead
  ├──► Product / Business Analyst (User Stories, Edge Cases, Acceptance Criteria)
  ├──► Product UX/UI Design Assistant [shared from Dept 05] (Flows & Screen States)
  │       ▼
  ├──► T3 Code Isolated Branch/Worktree (Application Developer via Codex; Claude optional 2nd review)
  ├──► Application QA / Test Agent (Tests, Regression, Defect Evidence — cannot self-approve)
  ├──► Independent QA Reviewer (Acceptance & Evidence Audit)
  │       ▼
  └──► Dorgham / Authorized Human (Protected Branch Merge & Production Release)
```

### Workflow 3: AI Reliability & Prompt Ops Loop (Internal Governance)
```text
Flaky Run / Token Spike / Quality Drift (Any Manager or QA)
  └──► AI & Analytics Manager → AI Workflows & Prompt Ops Bot
        ├── Evaluates logs/metrics (strictly isolated from client BI data)
        ├── Drafts versioned SKILL.md / AGENTS.md diff + Smoke Test Plan
        └──► Dorgham Reviews & Approves → Applied to Paperclip Company Skills
```

---

## 4. Recommended Edits to `departments/README.md`

1. Add a **Document Precedence Notice** at the top: `GLOBAL-OPERATING-RULES.md` > `MEDIA-BUBBLE-AGENT-TEAM-MASTER-MANUAL.md` > `department.json` > legacy `agents/seo-aeo-geo/README.md`.
2. Add the **2-Loop Escalation Cap** to prevent runaway Hermes token spend on Guardrail/QA rejections.
3. Add a **Cross-Runtime Handoff Table** explicitly defining what artifacts move between Paperclip/Hermes, T3 Code, OpenBot, and Nubo Bot.
4. Reference the new automated deployment scripts (`scripts/deploy-paperclip-departments.py` and `.ps1`) in the Setup Sequence.
