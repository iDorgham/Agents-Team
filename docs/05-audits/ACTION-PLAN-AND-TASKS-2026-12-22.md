# Consolidated Action Plan & Tasks (From All Audits)

**Date:** 22 December 2026  
**Sources:** [PROJECT-AUDIT-2026-12-22.md](../04-operations-and-sop/PROJECT-AUDIT-2026-12-22.md), [MEDIA-PIPELINE-AUDIT-2026-12-22.md](MEDIA-PIPELINE-AUDIT-2026-12-22.md), [GITHUB-ORG-WORKFLOW-AUDIT-2026-12-22.md](GITHUB-ORG-WORKFLOW-AUDIT-2026-12-22.md), [SKILLS-AUDIT-AND-IMPROVEMENTS.md](../02-skills-and-templates/SKILLS-AUDIT-AND-IMPROVEMENTS.md), and [FULL-REPO-AND-SKILLS-AUDIT-2026-12-22.md](FULL-REPO-AND-SKILLS-AUDIT-2026-12-22.md).  
**Constraint:** All tasks, roles, and skills are **agency-wide and generic** (no brand-specific, repository-specific, or client-specific bots or skills).

---

## P0 — Owner Decisions & Security Hygiene (Do Before Any Live Run)

| ID | Task | Owner | Acceptance Criteria | Status |
|---|---|---|---|---|
| **P0-1** | Decide on `.manus/` session files (`H6`) | Dorgham / Ops | Session revoked if active; `.manus/` deleted or archived securely | Open |
| **P0-2** | Verify GitHub repo visibility in `mediabubble-adv` (`F4`) | Dorgham / Engineering | Confirm intended visibility for `mediaBubble` and client project repos | Open |
| **P0-3** | Choose single system of record (`F3`) | Dorgham | Written decision: MediaBubble Launcher vs. Paperclip for tasks/approvals | **Decided (22 Dec): MediaBubble Launcher.** Paperclip only runs agent work |
| **P0-4** | Set pilot provider, pinned model, and spend caps (`M10`, `F2`) | Dorgham | Exact provider, model ID, per-job cap, monthly client cap, and backup approver recorded | Open |
| **P0-5** | Decide allowed session/MCP connectors (`Media Audit §9`) | Dorgham / Ops | Explicit allowlist; ad-spend/publish connectors disabled for pilot | Open |

---

## P1 — Immediate Repo & Tooling Fixes

| ID | Task | Owner | Acceptance Criteria | Status |
|---|---|---|---|---|
| **P1-1** | Fix `unittest` module discovery (`F5`) | Repo Maintainer | `python -m unittest tests.test_deployment_preflight` passes | **Fixed (22 Dec)** |
| **P1-2** | Honor `desiredSkills` in `.py` and `.ps1` deployers (`F6`) | Repo Maintainer | Deployer merges `skill_ref` + manifest `desiredSkills` without duplicates | **Fixed (22 Dec)** |
| **P1-3** | Remove `scrapling` WAF-bypass recommendation & align Hermes URL (`F7` / `M13`) | Repo Maintainer | `scrapling` removed from install guide & `install-hermes-toolkit.sh`; docs point to `hermes-agent.nousresearch.com` | **Fixed (22 Dec)** |
| **P1-4** | Pin Hermes installer skill/CLI versions & verify domain (`M12`) | Ops / Engineering | `install-hermes-toolkit.sh` uses verified domain and pinned versions | Open |
| **P1-5** | Write rollback & emergency stop SOP (`Audit §8`) | Ops / Engineering | Documented steps to disable agents, revoke keys, and halt runs | Open |

---

## P2 — Generic Skills & Template Hardening (Agency-Wide)

| ID | Task | Owner | Acceptance Criteria | Status |
|---|---|---|---|---|
| **P2-1** | Upgrade 8 remaining thin skills (Depts 01, 02, 03, `creator-partnerships`) (`F11`) | Repo Maintainer | Each has structured workflow, standard handoff header, and `templates/` file | **Fixed (22 Dec)** |
| **P2-2** | Standardize handoff headers across all templates (`Audit §4 Low`) | Repo Maintainer | Unified `approver` + `executor` + `evidence_source_ref` across all templates | Open |
| **P2-3** | Deduplicate `docs/02-skills-and-templates/` vs `departments/*/skills/*/templates/` | Repo Maintainer | Single source of truth or sync check in tests | Open |
| **P2-4** | Add generic `arabic-qa` skill for Dept 06 & Dept 10 (`F12`) | Content / Localization | Reusable Arabic copy & RTL QA checklist (no client/repo coupling) | Open |
| **P2-5** | Add generic `handoff-contract` and `evidence-ledger` shared skills (`F12`) | Dept 01 / Dept 09 | Company-level skills assignable via `desiredSkills` | Open |
| **P2-6** | Remove retired media models from docs & pin single gateway spec (`F10`) | Dept 05 / Dept 08 | `media_job_spec` + `asset_manifest` + rights ledger schemas added; retired models removed | Open |

---

## P3 — Sandboxing, Live Preflight & Pilot Validation

| ID | Task | Owner | Acceptance Criteria | Status |
|---|---|---|---|---|
| **P3-1** | Sandbox Dept 08 terminal roles (`M9`, `F8`) | Engineering / Ops | Container/worktree/OpenShell sandbox verified before enabling `file,terminal` | Open |
| **P3-2** | Run `--live-dry-run` against private Paperclip instance (`F9`) | Engineering | Zero unexpected creates/duplicates; `role` matching and `/api/openapi.json` verified | Open |
| **P3-3** | Add post-upload file hash verification & resume logic (`H4`) | Engineering | Deployer verifies uploaded `SKILL.md` / template hashes on rerun | Open |
| **P3-4** | Expand `tests/test_deployment_preflight.py` | Engineering | Covers `desiredSkills` merging, PowerShell parity, and partial-failure resume | Open |
| **P3-5** | Execute `SMOKE-TESTS.md` (20 role + 4 negative tests) on 1–2 pilot agents | QA / Dept 01 | All negative boundary tests pass with mocked data before Phase 2 | Open |
