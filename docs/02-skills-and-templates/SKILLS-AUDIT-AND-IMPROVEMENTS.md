# Skills Audit & Improvement Roadmap (38 Role Skills)

> Historical assessment. All 38 roles now have dedicated handoff templates. Use the [current contract](HANDOFF-CONTRACT.md) and the local package validator for current coverage. The findings below describe the earlier export.

**Audited Directory:** `departments/*/skills/*/SKILL.md` (38 files)

---

## 1. Quantitative Audit Summary

All 38 `SKILL.md` files have valid YAML frontmatter (`name`, `slug`, `description`) and follow a consistent governance structure (workflow, required inputs, output format, quality checks, stop/escalate). However, there is a **major depth disparity** across departments:

| Department | Skills | Line Count Range | Maturity Tier | Key Finding |
|---|---:|---:|---|---|
| **04. Search / SEO-AEO-GEO** | 6 | 47–52 lines | **Tier 1 (Strong)** | Rich domain rules, sampling/evidence discipline, clear output tables |
| **07. Advertising & Growth** | 3 | 39–44 lines | **Tier 1 (Strong)** | Detailed pacing/fatigue/test-matrix schemas, strong spend guardrails |
| **10. Optional Services** | 3 | 40–43 lines | **Tier 1 (Strong)** | Clear CRO/CRM/RTL localization constraints |
| **01. Agency Governance** | 3 | 34–35 lines | **Tier 2 (Solid)** | Clean routing & QA rules; needs explicit loop-cap & severity rubric |
| **02. Client Delivery** | 1 | 36 lines | **Tier 2 (Solid)** | Good intake contract; needs standard brief & milestone templates |
| **03. Research & Intelligence** | 3 | 34–35 lines | **Tier 2 (Solid)** | Good source/date rules; needs standardized Evidence Packet JSON/MD schema |
| **05. Branding & Design** | 7 | **31 lines** | **Tier 3 (Thin)** | Compressed single-paragraph workflows; lacks `DESIGN.md` token spec, prompt syntax, and asset-spec templates |
| **06. Content & Social** | 4 | **31 lines** | **Tier 3 (Thin)** | Lacks platform-specific format specs (IG/TikTok/LinkedIn/X), UTM convention, and crisis-triage severity matrix |
| **08. Application Development** | 5 | **32–36 lines** | **Tier 3 (Thin)** | Lacks T3 Code worktree handoff contract, PR checklist, and security/OWASP gate |
| **09. AI & Analytics** | 3 | **32 lines** | **Tier 3 (Thin)** | Lacks concrete eval rubric, token-cost tracking format, and UTM attribution join spec |

---

## 2. Five High-Impact Improvements Needed Across All 38 Skills

### Improvement 1: Expand Tier-3 Skills (19 Skills in Depts 05, 06, 08, 09) with Structured Templates & Examples
Right now, 19 of the 38 skills are 31–32 lines with inline numbered lists (`1. ... 2. ... 3. ...`). Because Paperclip loads skills progressively on demand, adding **reusable Markdown output templates** (or `templates/` subdirectories inside each skill folder) dramatically improves output consistency without bloating every agent's base prompt.
- **Dept 05 (Branding & Design):** Add `DESIGN.md` token schema, Visual Prompt Packet template (subject/lighting/camera/negative constraints/safe zones), and Figma/Canva handoff checklist.
- **Dept 06 (Content & Social):** Add Platform Spec Sheet (character limits, hook lengths, aspect ratios per channel), standardized UTM builder table, and 4-tier Community Crisis Triage matrix (P0 Legal/Safety → P3 General FAQ).
- **Dept 08 (Application Development):** Add T3 Code Worktree Handoff template (branch name, acceptance criteria, test command, rollback note) and Pre-Merge QA Checklist.
- **Dept 09 (AI & Analytics):** Add Prompt/Skill Diff Evaluation Rubric (accuracy, hallucination, token cost, latency) and Client BI Scorecard template.

### Improvement 2: Add Explicit `references/` Subdirectories to High-Complexity Skills
Paperclip's Skills API (`POST /api/companies/{companyId}/skills/import` and `PATCH .../files`) supports multi-file skill folders (`SKILL.md` + `references/`, `templates/`, `scripts/`). Moving lookup tables (e.g., platform ad specs, UTM taxonomy, severity definitions, Search test cases) into `references/` keeps `SKILL.md` fast to scan while giving specialists authoritative references on demand.

### Improvement 3: Standardize Machine-Parseable Handoff Headers
Every skill's `## Output format` should begin with a uniform YAML/Markdown **Handoff Header** so downstream agents (and Paperclip automations) can parse deliverables reliably:
```yaml
handoff:
  client_project: ""
  deliverable_id: ""
  version: "v1.0"
  owner: ""
  next_owner: ""
  status: "draft" # draft | proposed | in_review | needs_changes | approved | executed | blocked
  evidence_packet_ref: ""
  approval_required: true
```

### Improvement 4: Embed the 2-Loop QA Cap & Anti-Slop Quality Bar
- Add the **2-Loop Escalation Cap** to `brand-compliance-guardrail`, `independent-qa-reviewer`, and all manager skills.
- Add an **Editorial Anti-Slop Check** to `content-script-studio`, `search-content-strategist`, and `client-reporting-delivery-coordinator` (no generic AI filler, no unverified superlatives, concrete numbers with source dates).

### Improvement 5: Add 4 High-Leverage Missing Skills (Phase 2/3 Expansion)
While keeping the 38-role org chart lean, consider adding these **company-level utility skills** in Paperclip (assignable to multiple roles as secondary `desiredSkills` when needed):
1. `mediabubble-handoff-contract` — Shared handoff header & status rules (eliminates repeating boilerplate in every `AGENTS.md`).
2. `mediabubble-evidence-ledger` — Standardized citation, freshness, confidence, and observation-vs-estimate table format for Depts 03, 04, 07, 09.
3. `mediabubble-t3-code-bridge` — Exact protocol for handing a Paperclip spec into T3 Code (Codex/Claude) and returning PR + test evidence.
4. `mediabubble-creative-production-brief` — Structured prompt & asset-packaging spec bridging Visual Art Direction / Motion Design to ComfyUI, HyperFrames, Canva, or human designers.

---

## 3. Prioritized Implementation Plan (5-Step Workflow)

1. **Improvements:** Upgrade the 19 Tier-3 skills (start with Depts 05 & 06 since they drive marketing/design campaigns) and reconcile the 3 README reporting/execution conflicts.
2. **Settings:** Keep the 38 role skills exclusively in Paperclip's company Skills library (never copied into `~/.hermes/skills/`). Enable `skills.write_approval: true` in Hermes so agents cannot self-edit skills silently.
3. **Backend:** Use `scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --update-existing-skills` to push updated `SKILL.md` versions cleanly with idempotency keys and Paperclip version history.
4. **Marketing:** Validate upgraded Dept 04 (Search), Dept 05 (Brand/Design), and Dept 06 (Content/Social) skills on one real client pilot brief in draft-only mode.
5. **Delivery:** Run `SMOKE-TESTS.md` (all 20 role tests + 4 negative security tests) and have `ai-workflows-prompt-ops` track token cost and QA pass rates before promoting any department beyond draft-only.
