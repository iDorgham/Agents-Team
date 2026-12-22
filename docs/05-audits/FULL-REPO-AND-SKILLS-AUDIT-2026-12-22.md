# Full Repository & Skills Audit

**Date:** 22 December 2026  
**Scope:** Full read-only scan of `Bots-paperclip` (38 roles, 10 departments, deployers, installer, docs, tests) synthesized with prior audits ([PROJECT-AUDIT-2026-12-22.md](../04-operations-and-sop/PROJECT-AUDIT-2026-12-22.md), [MEDIA-PIPELINE-AUDIT-2026-12-22.md](MEDIA-PIPELINE-AUDIT-2026-12-22.md), [GITHUB-ORG-WORKFLOW-AUDIT-2026-12-22.md](GITHUB-ORG-WORKFLOW-AUDIT-2026-12-22.md), [SKILLS-AUDIT-AND-IMPROVEMENTS.md](../02-skills-and-templates/SKILLS-AUDIT-AND-IMPROVEMENTS.md)).  
**Design Constraint:** All roles, skills, and improvements remain **generic and agency-wide** — no brand-specific, repository-specific, or client-specific bots or skills.

---

## 1. Executive Summary

- **Repository integrity is strong offline:** All 10 departments and 38 roles (`AGENTS.md`, `SOUL.md`, `SKILL.md`) are present, UTF-8 clean (0 BOMs), synchronized with `departments/GLOBAL-OPERATING-RULES.md`, and pass the offline 38-agent topological dry run.
- **Several prior audit defects are already closed:** Session isolation (`persistSession: False`), BOM removal, `--apply` / `-Apply` safety gates, dated dry-run receipts, explicit `--provider` / `--model` pinning (refusing `auto`), `.manus/` gitignore, and reporting-line fixes are in place.
- **Key remaining gaps fall into four buckets:**
  1. **Security & policy:** `.manus/` still sits on disk with token-shaped files; terminal-enabled roles lack OS/container sandboxing; `HERMES-SKILLS-PLUGINS-INSTALL-GUIDE.md` and `install-hermes-toolkit.sh` still reference `scrapling` ("Cloudflare/WAF bypass") and an inconsistent installer domain.
  2. **Deployer & test gaps:** `python -m unittest tests.test_deployment_preflight` failed without `tests/__init__.py`; `deploy-paperclip-departments.py` / `.ps1` ignored extra `desiredSkills` from `department.json`; live Paperclip preflight (`--live-dry-run`) has never run.
  3. **Skills & templates parity:** 30 of 38 skills now have structured templates, but **8 skills** (Depts 01, 02, 03, and `creator-partnerships` in Dept 07) remain under 40 lines without `templates/`. Template headers also have minor drift (`approval_owner` vs `approver`, missing `executor`).
  4. **Org workflow & cost/rights governance:** MediaBubble already operates **MediaBubble Launcher** (CRM, campaigns, approvals, OPUS), Claude Code, and Cursor. The team must choose one system of record before live Paperclip deployment, add deterministic spend caps/retries, and establish a rights/consent ledger before any generative media runs.

---

## 2. Verification Baseline (22 December 2026)

| Check | Result | Notes |
|---|---|---|
| `departments/` role/skill inventory | **PASS (38/38)** | 38 `AGENTS.md`, 38 `SOUL.md`, 38 `SKILL.md`; 0 BOMs; 0 missing global rule lines |
| Offline deployer dry run (`--phase all --dry-run`) | **PASS (38/38)** | Topologically ordered; unique slugs |
| `py -3 -B tests/test_deployment_preflight.py` | **PASS (3/3)** | Mocked local HTTP API |
| `py -3 -m unittest tests.test_deployment_preflight` | **FAIL (pre-fix)** | `ModuleNotFoundError` due to missing `tests/__init__.py` |
| Thin skills (< 40 lines, 0 templates) | **8 / 38** | Dept 01 (3), Dept 02 (1), Dept 03 (3), Dept 07 `creator-partnerships` (1) |
| Live Paperclip `--live-dry-run` / `--apply` | **NOT RUN** | No running Paperclip instance or API key configured |
| PowerShell deployer live execution | **NOT RUN** | Blocked by local ExecutionPolicy in prior validation |

---

## 3. Consolidated Findings (Open vs. Closed)

### Already Closed (Verified in Repo)
- `H1`: `persistSession: False` in both `.py` and `.ps1` deployers.
- `H5`: 0 UTF-8 BOMs across all 114 role/skill Markdown files.
- `H7`: Repository tracked in git; `.manus/` ignored via `.gitignore`.
- `M1–M8`, `M11`: Project `AGENTS.md` added; `--apply`/`-Apply` required; dated receipts; reporting lines and draft-only pilot wording aligned; 2-loop revision cap in `GLOBAL-OPERATING-RULES.md`.
- Provider/model pinning: `--provider` and `--model` reject `auto` and blank values.

### Open Findings to Fix or Decide
| ID | Severity | Area | Finding | Required Action |
|---|---|---|---|---|
| **F1** | High | Secrets / Hygiene | `.manus/` still exists locally with token-shaped outputs | Owner decides: revoke session and delete `.manus/` |
| **F2** | High | Cost & Runtime | No per-job cost cap, monthly budget cap, retry/backoff policy, or global stop switch (only `timeoutSec: 1800`) | Add budget/retry contract before any paid pilot |
| **F3** | High | Org Architecture | Overlap between Paperclip 38-agent plan and MediaBubble Launcher (`/crm`, `/campaigns`, `/opus`) | Choose one system of record for tasks and approvals |
| **F4** | High | GitHub Visibility | Prior org audit flagged `mediaBubble` and client repos (`Waves`, `Waves-Platform`) listed as Public | Verify repository visibility in GitHub org settings |
| **F5** | Medium | Test Runner | `python -m unittest tests.test_deployment_preflight` fails without `tests/__init__.py` | **Fix now:** add `tests/__init__.py` |
| **F6** | Medium | Deployer | `deploy-paperclip-departments.py` / `.ps1` hardcode `[skill_ref]` and ignore additional `desiredSkills` in `department.json` | **Fix now:** preserve `skill_ref` + manifest `desiredSkills` |
| **F7** | Medium | Policy / Docs (M13) | `HERMES-SKILLS-PLUGINS-INSTALL-GUIDE.md` and `install-hermes-toolkit.sh` include `scrapling` ("Cloudflare/WAF bypass"), violating security rules | **Fix now:** remove `scrapling` and align installer URL |
| **F8** | Medium | Sandboxing (M9) | 4 Dept 08 roles have `file,terminal` toolsets with no OS/container sandbox enforced | Enforce sandboxed runner / OpenShell before live Dept 08 use |
| **F9** | Medium | Live Verification (H2/H4) | Live `--live-dry-run`, `role`-based dedup, and multi-file skill hash verification unverified against real Paperclip | Run `--live-dry-run` against private instance; add hash check |
| **F10** | Medium | Media & Rights | Generative model shortlist includes retired models; no `media_job_spec`, `asset_manifest`, or rights/consent ledger | Implement deterministic spec/manifest/ledger + single gateway |
| **F11** | Low | Skills Parity | 8 skills in Depts 01, 02, 03, 07 lack `templates/` and structured handoff blocks; template headers vary (`approval_owner` vs `approver`, missing `executor`) | Upgrade remaining 8 skills; standardize header fields |
| **F12** | Low | Agency-Wide Gaps | Missing generic agency skills for Arabic QA (`arabic-qa`), standardized handoff/evidence contracts, and creative production brief | Add generic, client-agnostic utility skills in Phase 2/3 |

---

## 4. Generic Capability & Skill Recommendations (No Brand/Repo/Client Bots)

Per project direction, **do not create bots or skills tied to a specific brand, repository, or client**. Instead, close verified agency-wide workflow gaps using **generic, reusable skills** (assignable via `desiredSkills`) and **one generic production role** when volume justifies it:

1. **`arabic-qa` (Generic Skill — Dept 06 & Dept 10):** Agency-wide Arabic copy quality, dialect/register consistency (e.g., Masri/MSA/Gulf per brief), and RTL formatting check.
2. **`handoff-contract` & `evidence-ledger` (Generic Skills — All Depts):** Shared YAML handoff header (`client_project`, `owner`, `next_owner`, `status`, `evidence_source_ref`, `approver`, `executor`) and citation/freshness rules so boilerplate isn't duplicated across 38 `AGENTS.md` files.
3. **`creative-production-brief` (Generic Skill — Dept 05):** Standardized visual/motion prompt packet with `rights_status` (`cleared | needs_license | illustrative_only`), `likeness_present: false`, and cost estimate fields.
4. **`ai-media-producer` (Future Generic Role — Dept 05, R7):** Add only after rights ledger, spend caps, and a single media gateway are approved; start as a human operator using the templates.
