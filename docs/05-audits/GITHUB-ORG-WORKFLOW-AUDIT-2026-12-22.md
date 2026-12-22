# GitHub Organization and Workflow Fit Audit

**Date:** 22 December 2026
**Scope:** the local project (`Bots-paperclip`) and the `mediabubble-adv` GitHub organization, read-only.
**Method:** GitHub CLI read calls for repository metadata, latest commits, top-level files, and selected documents. Code search was used for named tools, but the search service hit a rate limit partway through. No clones, branches, issues, pull requests, comments, or other changes were made. No credential was printed or copied.
**Status:** findings and recommendations only. Nothing has been implemented.

## 1. Executive summary

- **MediaBubble already runs real work with AI tools.** The organization's repositories use Claude Code and Cursor, and the internal app **MediaBubble Launcher** covers tasks, CRM, time, approvals, chat, and an autonomous marketing module (OPUS).
- **The 38-role plan in this repository overlaps heavily with the Launcher.** The most important next decision is to choose one system of record for tasks and approvals. The likely choice is the Launcher, with this repository supplying roles, skills, and rules to it.
- **Named tools are mostly unverified in the organization.** Paperclip, Nubo Bot, T3 Code, and OpenBot have no evidence of use there. Hermes appears only as a pending deployment in one client project. Codex has a reference file only. Antigravity is unknown because the search was rate-limited.
- **Two risks need checking first:** a repository whose visibility is contradictory, and a client project that appears to be public.

## 2. Local project (at audit time)

- Local branch `bots-paperclip-deployer-fixes`, HEAD `467d7716`. The local project has **no git remote**, so it is not linked to the organization.
- The working tree was clean except for the untracked `manus-slides/` folder.
- Main components: `departments/` (10 departments, 38 role folders), deployer scripts, the Hermes installer, offline tests (3 passing), and documentation.

## 3. Repository coverage

Organization: `mediabubble-adv`. Its profile describes a full-service marketing agency. A second organization visible to the same account, `DoPlan-dev`, is an unrelated project-management tool and was not inspected.

| Repository | Visibility | Branch | Latest commit (date) | Depth reviewed | Relevance |
|---|---|---|---|---|---|
| mediaBubble | Public (listed; see section 7) | master | a2b33b7713 (2026-07-16) | README, AGENTS.md, PRODUCT.md, top-level list, CI workflow list | Core: agency site, Launcher, brand documents |
| brand-studio | Public | main | 8b0876c704 (2026-08-01) | README, top-level list | Brand campaigns, approvals, AI generation |
| brandos | Private | feat/brandos-foundation | 11d47f213b (2026-07-16) | AGENTS.md, README, top-level list | Brand profiles, Instagram generation |
| arabic-skill | Public | main | f673b5e391 (2026-07-11) | README, top-level list, 7 workflows | Arabic content product (npm, MIT licence) |
| Waves-Platform | Public | feat/booking-core | 7ad99a3735 (2026-12-01) | README, plan.md | Client project (hospitality) |
| Waves | Public | feat/m0-kickoff | 83c7982f27 (2026-11-28) | 00_Project_Overview.md, file list | Client research project |
| Lotfy-Clinic | Private | main | 9411a92bb0 (2026-11-30) | README only | Client; content not reviewed |
| demo-repository | Private | main | a39f9138d8 (2026-06-30) | Metadata, top-level list | Demo; not relevant |
| .github | Public | main | 9a657e771f (2026-06-30) | Metadata | Organization profile |
| .github-private | Private | main | 36d64e2b9c (2026-06-29) | Metadata | Organization profile |
| Arabic-Skill-Website | Public | — | — | Empty | Not inspectable |
| ai-skills | Public | — | — | Empty | Not inspectable |

No repository is archived.

## 4. Verified workflows

Each workflow shows the repository evidence and a confidence level.

**A. Client intake and CRM** — *high*
- Evidence: `mediaBubble/AGENTS.md`, Launcher modules `/crm` (clients, invoices, quotations).
- Gap: intake is not linked to any brief template in the repositories.

**B. Briefing, planning, and approvals** — *high*
- Evidence: `brand-studio/README.md` describes "gated approval workflows" for client reports. `mediaBubble/AGENTS.md` lists Launcher `/campaigns`.
- Failure point: approvals are enforced in code in one product but not in the others.

**C. Brand and creative direction** — *high*
- Evidence: `mediaBubble/PRODUCT.md` (brand "Obsidian Creative Studio"); `docs/brand/DESIGN.md`; `brandos/README.md` ("brand profiles, Brand Brain"); `brand-studio/README.md`.
- Gap: two products (brandos and brand-studio) both create brand profiles and generate assets.

**D. Website and app delivery** — *high*
- Evidence: `mediaBubble` (Vercel deployments; CI workflow `ci.yml`); `Waves-Platform/plan.md`: a staged visual review before any build, and "Public publication is not authorized."

**E. Arabic content quality** — *high*
- Evidence: `arabic-skill/README.md` (Masri-first Arabic content skill); `mediaBubble/AGENTS.md`: pipeline "strategist → creator → arabic-qa"; `arabic-skill/.github/workflows`: `generate-content.yml`, `validate.yml`, `golden-harness-nightly.yml`, `npm-publish.yml`, `release.yml`, `research-snapshot-monthly.yml`, `slack-audit.yml`.

**F. AI services and automation** — *medium*
- Evidence: Launcher `/ai`, `/chat`, `/automation`, and OPUS at `/opus` (code in `lib/opus/`, specifications in `docs/opus/`), per `mediaBubble/AGENTS.md`. Gemini, Supabase, and Resend in `brand-studio/README.md`. Gemini and Imagen/SDXL in `brandos/README.md`.

**G. Generative image, video, and audio** — *medium*
- Evidence: `brandos` (Imagen and SDXL); `Waves/brand-spec.md` (sourcing and rights notes; "Two honest photo slots await licensed photographs").
- Video and audio: no evidence found in the repositories inspected.

**H. QA, revision, handoff, and reporting** — *medium*
- Evidence: `mediaBubble/AGENTS.md` requires `pnpm run check:i18n` before merge and `npm run test:launcher` before launcher changes. `Waves-Platform/plan.md`: save a version checkpoint and send the user to a preview for feedback.
- Gap: no client-feedback loop appears in the repositories inspected.

**Failure points and repeated manual work** (evidence in `mediaBubble/AGENTS.md`):
- Many environment-specific steps are recorded as notes: environment-sync scripts, development-server resets, and Vercel project settings. This operational knowledge sits in one file.
- `Waves-Platform/README.md` records local tooling failures on a Windows desktop and warns against reinstalling global tools to run checks.
- Scripts that must not run on finalised files (`clarify-marketing-ae.mjs`) are protected only by a note.

**Ownership:** `Waves/00_Project_Overview.md` assigns work to roles named "Research", "Conductor", and "Auditor". That is evidence of an agent-style team pattern in one client project. It is not connected to this repository.

## 5. Tool ecosystem: verified status

| Tool | Organization evidence | Local evidence | Status | Recommendation |
|---|---|---|---|---|
| Claude Code | `.claude/` folders in `mediaBubble`, `arabic-skill`, `brandos` (CLAUDE.md); about 30 code-search hits | Named as an optional reviewer in project notes | **Configured in the organization** | Keep |
| Cursor | `.cursor/` folders in `mediaBubble` and `arabic-skill` | Not separately checked | **Configured in the organization** | Keep |
| Codex | Reference file only (`.agents/skills/impeccable/reference/codex.md`) | Named as a preferred coder | Partly evidenced | Investigate |
| Paperclip | None. The one code hit is a paperclip icon from a UI library | Control plane in project docs | Documented only | Investigate |
| Hermes | One client project: "Hermes deployment … pending" (`Waves/00_Project_Overview.md`) | Runtime in project docs | Proposed in one project | Investigate |
| Antigravity | Unknown (search rate-limited) | Installer profile and docs | Unknown | Investigate |
| T3 Code | None | 24 local documentation files | Documented only | Investigate |
| Nubo Bot | None | 4 local documentation files | Documented only | Investigate; do not retire on this basis |
| OpenBot | None | 3 local documentation files | Documented only | Investigate; do not retire on this basis |

## 6. Workflow fit matrix

| Workflow | Current support | Best-fit agent or tool | Missing | Human checkpoint | Evidence |
|---|---|---|---|---|---|
| Intake and CRM | Launcher `/crm` | Launcher (keep) | Brief template linked to CRM | Account manager confirms scope | `mediaBubble/AGENTS.md` |
| Approvals | `brand-studio` gated approvals; Launcher | Launcher | One approval model across products | Named approver | `brand-studio/README.md` |
| Brand direction | `brandos`, `brand-studio`, `DESIGN.md` | Department 05, reading `DESIGN.md` | Single brand source | Design lead | READMEs |
| Arabic copy | `arabic-skill` | Department 06 with `arabic-skill` checks | Link to local drafts | Native reviewer | `arabic-skill` workflows |
| Client research | `Waves` overview | Department 03 | Link to approved sources | Owner | `Waves/00_Project_Overview.md` |
| Media generation | `brandos` (Imagen, SDXL) | Department 05 prompt packets | Rights records | Creative approval | `Waves/brand-spec.md` |
| Publication | Vercel and CI for sites | Human only | Publish approval record | Named publisher | `Waves-Platform/plan.md` |

## 7. Risks and unknowns

- **Visibility, contradictory:** `mediaBubble` is listed as public, but its own AGENTS.md says the repository is private. **Verify before any further action.**
- **Visibility, client work:** `Waves-Platform` and `Waves` are listed as public and contain client work. Confirm that this is intended.
- **Client data:** `Lotfy-Clinic` is private, and only its README was read. Clinic data may be sensitive; a data-handling check is needed before AI work touches it.
- **Secrets:** no secret scan of the organization's repositories was run. Environment-variable names appear in notes; `.env.example` files are committed by design.
- **Public publication:** `arabic-skill` publishes an npm package through CI (`npm-publish.yml`). This may be intended; confirm it is approved.
- **Ownership:** no repository names a single accountable owner for AI work.
- **Access limits:** code search hit a rate limit, so counts for Hermes and Antigravity are unknown. Two repositories are empty.
- **Cost:** no budget or spend cap appears in any repository.

## 8. Prioritised next steps

1. Verify the visibility of `mediaBubble`, `Waves-Platform`, and `Waves`. Read-only and quick.
2. Choose the system of record for tasks and approvals (the Launcher is the likely choice).
3. Confirm whether `brandos` or `brand-studio` is current.
4. Run a research pilot on one client project, with approved sources only.
5. Add `arabic-skill` checks to a content pilot.
6. Plan consolidation only after steps 2 and 3.
7. Plan media generation last, after rights and budget decisions.

## 9. Phased target setup (proposed)

- **Phase 0, decisions:** system of record; which brand product is current; visibility checks.
- **Phase 1, research pilot:** department 03 on one client project, approved sources only. Acceptance: a sourced brief reviewed by a person; nothing leaves the repository.
- **Phase 2, Arabic quality:** `arabic-skill` checks on department 06 drafts, read-only at first. Acceptance: the QA result is recorded in the draft.
- **Phase 3, consolidate:** merge `brand-studio` and `brandos` if the owner agrees. Keep the Launcher as the record for tasks and approvals. Reduce the 38 roles to those the Launcher does not cover.
- **Phase 4, media generation:** only after rights and budget are set. Start from providers the organization already uses, under the rules in `docs/04-operations-and-sop/MEDIA-PRODUCTION-PIPELINE.md`.
- **Defer or leave unchanged:** live Paperclip setup, Nubo Bot, OpenBot, and T3 Code until their integration needs are shown.

## 10. Not reviewed

- Application code and tests in every repository.
- Issues and pull requests.
- Branches other than the default branch, and history beyond the latest commit.
- The contents of `Lotfy-Clinic` beyond its README.
- The empty repositories `Arabic-Skill-Website` and `ai-skills`.
- The metadata-only repositories `.github`, `.github-private`, and `demo-repository`.
- A secret scan of the organization's repositories.

## 11. Approval required before any change

- Changes to the `departments/` roles, to reduce or merge them.
- Changes to the Paperclip deployer or the Hermes installer.
- Any connection to Paperclip, Hermes, or a model provider, and any live call.
- Any change in the `mediabubble-adv` organization: visibility, branches, or pull requests.
- Any clone or download of an organization repository.
