# Media Production Pipeline Audit

**Date:** 22 December 2026
**Scope:** read-only review of the local project (`Bots-paperclip`) for its image, video, and audio pipeline, its rights controls, cost controls, and tool choices.
**Method:** file reads, searches, and git status only. No service was contacted, no generation or deployment ran, and no tests ran. Vendor facts come from the 22 December pass. They were not re-fetched for this document, so check them before use.
**Status:** findings and proposals only. Nothing in this audit has been implemented, and nothing is approved for use.

## 1. Executive summary

- The media workflow exists only as roles, skills, and templates. No generator, asset store, rights ledger, or spend control is configured.
- The approval rules are sound in writing: spend, external generation, and publication all need a named human. No tool enforces them yet.
- Several media and ad-platform connectors are attached to the Claude session used for this work. The repository does not mention them and does not limit what they can do.
- The top three issues are: the `.manus/` folder (since fixed by a `.gitignore` rule), session connectors with no scope, and no spend caps.

## 2. Git and project state (at audit time)

- Branch `bots-paperclip-deployer-fixes`, HEAD `1aea9475`, two commits ahead of `dorgham-liquid-glass-v1`, no upstream.
- Uncommitted: `README.md` (audit link) and the audit document. Untracked: `manus-slides/`, `.manus/`.
- Nothing was staged or changed during this audit.

## 3. Pipeline map

| Stage | Owner (role) | Tools | Status | Gap |
|---|---|---|---|---|
| Client intake | Client Delivery Manager | file | Documented only | No rights, budget, or likeness fields at intake |
| Ideas and concepts | Creative Brand Director | file | Documented only | No idea scoring |
| Scripts and storyboards | Content & Script Studio; Motion/Video Design | file | Templates only | Scripts not linked to assets |
| Image generation | Visual & Art Direction | file (no generator) | Documented only | Generator not chosen; examples name ComfyUI, Flux, Nano-Banana |
| Video generation and edit | Motion/Video Design | file | Documented only | Route undecided: HyperFrames, human editor, or AI B-roll |
| Audio, voice, avatar | none | none | Not found | No music, voice, or avatar path or consent record |
| Review | Independent QA; Brand & Compliance | file | Configured, not run | Revision cap added |
| Rights and approvals | All roles (prose) | none | Documented only | No ledger; approver hard-coded as a named owner |
| Delivery, versions, retention | Content & Social Manager | file, web | Not found | No manifest, no retention rule |

## 4. Component inventory and decisions

| Component | Location | Status | Recommendation |
|---|---|---|---|
| Visual & Art Direction (role, skill, template) | `departments/05-branding-design/` | Configured, unverified | Improve: rights fields added; generator examples to be replaced by a pinned choice |
| Motion/Video Design | same, `skills/motion-video-design/` | Configured, unverified | Improve: add asset manifest link |
| Content & Script Studio | `departments/06-content-social/skills/content-script-studio/` | Configured | Keep: claim ledger is sound |
| Creator Partnerships | `departments/07-advertising-growth/` | Configured; `file,web` | Keep as draft-only; check the web toolset |
| Paid Media Ad Ops; Advertising Growth Manager | `departments/07-advertising-growth/` | Configured; spend-related | Investigate: no spend cap in any configuration |
| AI Workflows & Prompt Ops | `departments/09-ai-analytics/` | Configured | Improve: could own a prompt and model registry |
| DevOps AI Integration | `departments/08-application-development/` | Configured; `file,terminal` | Investigate as the owner of the gateway |
| Hermes "creative" install profile | `scripts/install-hermes-toolkit.sh` | Not run | Investigate before any install |
| Session connectors (audio, video, image, ad-platform tools) | The Claude session, not the repository | Connected to the session; not called | Decide which, if any, may touch client work |

Two of the session connectors can launch campaigns or change budgets. They were listed, not called.

## 5. Model and tool shortlist

Every entry is **proposed, not configured**. The repository pins no model ID; the deployer leaves `model` blank by default.

| Option | Modality | Route | Key limits (22 Dec pass) | Rights status |
|---|---|---|---|---|
| Runway gateway | Image, video | Official API and SDK | New accounts start at $100 monthly spend | Legal and contract review required |
| Nano Banana 3 (via Runway) | Product images | Runway API | Invisible SynthID watermark | Review required |
| GPT-Image-2.6 Sunburst (via Runway) | Precise edits | Runway API | Weak text placement | Review required |
| gen4.5 (Runway) | Drafts | Runway API | $0.12 per second | Review required |
| Kling 3.0 Pro (via Runway) | Final short clips | Runway API | $0.12 per second; $0.17 with audio | Review required |
| FLUX 3.1 | Brand-colour images | BFL API | Image links expire in 10 minutes | Review required |
| Veo 3.1 (`veo-3.1-generate-001`) | Video | Google Cloud | Conflicts with the preview shutdown below | Verify the ID is still served |
| HeyGen Avatar 6 | Talking heads | Official API | Requires the person's consent | Excluded from the pilot |

**Retired by the dates in the 22 December pass:** Imagen 4 (17 August 2026), Veo 3.1 previews (22 October 2026), Sora 2 (24 September 2026), and GPT Image 1 (23 October 2026). All four are past their shutdown dates.

## 6. Cost and rate-limit policy (proposed)

| Limit | Scope | Default action | Escalation |
|---|---|---|---|
| Estimated cost cap | Each job | Block if the estimate exceeds the cap | Named approver |
| Monthly budget | Each client | Warn at 80%; hard stop at 100% | Owner |
| Preview before final | Each job | Previews by default | Final needs approval |
| Multi-variant or long video | Each job | Estimate and approval first | Approver |
| Concurrency | Each provider | Queue beyond two jobs | Ops owner |
| Retries | 429, 5xx, timeouts | Backoff with jitter; honour `Retry-After`; maximum 3; check job status before any paid retry | Ops owner |
| Fallback model | Any change | No silent switch | Approver |
| Stop switch | Global and per client | Disable the key or tool | Owner |

Vendor rate limits and prices were not verified. The existing deployer sets only `timeoutSec` (default 1800) and a provider. Those are the only runtime limits in the repository.

## 7. Compliance, copyright, and licensing

This is a risk and documentation review, not legal advice.

| Asset or activity | Evidence required | Term to verify | Approval owner | Record | Status |
|---|---|---|---|---|---|
| Client brand assets | Written permission for generated or edited use | Client licence scope | Client Delivery Manager and named approver | Rights ledger row | Prose only |
| Stock footage, music, fonts | Licence receipt | Territory, term, media | Named approver | Ledger row | Not in workflow |
| Real people in generated media | Signed release | Provider policy | Human; legal review | Consent record | Not found; excluded from pilot |
| Voice cloning or narration | Consent | Provider policy | Human; legal review | Consent record | Not found; excluded from pilot |
| Avatars | Consent | Provider consent terms | Human; legal review | Consent record | Not found; excluded from pilot |
| Generated outputs | None | Ownership and commercial use per tier | Legal and contract review | Terms snapshot | Unverified |
| Client inputs used for training | None | Provider data policy | Legal and contract review | Terms snapshot | Unverified |
| Provenance and watermarks | None | Vendor watermarking and labelling | Human | Manifest field | Partial |
| Music synced to video | Sync and master licence | Licence scope | Named approver | Ledger row | Not found |
| Paid partnership and ad disclosure | None | Per-platform rules | Human | Disclosure field | Templates mention disclosures only |

## 8. Recommended team components

Keep judgement in agents, deterministic steps in code, and approvals and consent with humans.

| Module | Responsibility | Input | Output | Approval gate |
|---|---|---|---|---|
| Brief intake (human form) | Rights, budget, deliverables | Client brief | `media_brief` (proposed) | Client delivery and named approver |
| Creative and prompt packet (existing roles) | Prompts, specs, scripts | `media_brief` | Visual packet; motion spec | Design lead |
| Job runner (deterministic; not built) | Submit, poll, download, checksum | Approved `media_job_spec` | `asset_manifest` rows | `approval_id` required |
| Rights and provenance ledger (deterministic) | Record rights per asset | `asset_manifest` | Ledger rows | Legal review for likeness or voice |
| QA review (existing role) | Pass or needs changes | Manifest and spec | Review report | Human after review |
| Edit and export (human producer) | Final cut, versioned export | Approved assets | Export with version | Creative approval, then separate publish approval |

**Proposed `media_job_spec` keys:** `job_id`, `client_project`, `approval_id` (required for paid jobs), `provider` and `model_id` (pinned), `modality`, `estimate_usd`, `cap_usd` (at least the estimate), `idempotency_key`, `source_refs[]`, `rights_status` per source, and `likeness_present` (false in the pilot).

**Proposed `asset_manifest` row:** `asset_id`, `job_id`, `provider_job_id`, `model_id`, `cost_actual_usd`, `checksum_sha256`, `storage_uri`, `expires_at`, `retention_until`, `rights_status`, `approval_id`, `qa_status`.

**Five-part plan for the job runner:**
1. **Improvements:** rights-cleared media with cost visibility. Measure: every asset has a ledger row and approval ID; no unapproved spend.
2. **Settings:** one provider, one pinned model, caps per client and job, approval for paid runs, previews by default, no likeness or voice in the pilot.
3. **Backend:** one gateway with its key in a secret store; job queue with status polling; backoff and retry limits; checksum and storage; per-job metering; no silent fallback.
4. **Marketing:** not applicable to the internal runner. Client-facing formats stay with Content & Social.
5. **Delivery:** independent QA; rights check; creative approval; separate publish approval; versioned export; retention period to be set; cost reporting per client.

## 9. Configuration and MCP validation

| Step | Status | Evidence | Risk | Next safe action |
|---|---|---|---|---|
| Repository state | Pass | Section 2 | None | None |
| Configuration sources | Pass | No MCP, environment, or model configuration in the repository; no `CLAUDE.md` | Nothing to validate | None |
| Reference tracing | Pass | Provider, model, and timeout passed to the adapter | Silent defaults (since fixed) | Confirm pinned values |
| Structure | Not applicable | No schema for the adapter | Unchecked shape | Add a schema with the pilot |
| Required environment names | Not verified | Secret-shaped scan found nothing; name check not run | Unknown | Run during the pilot |
| Secret handling | Issue found | `.manus/` was not ignored | High | Ignored since; decide on revocation |
| MCP definitions | Not applicable (repository) | None in repository | Scope unknown | Decide allowed set |
| MCP trust | Issue found | Session tools include campaign and budget actions; no allowlist | High | Disable unapproved connectors |
| Limits and retries | Issue found | Only `timeoutSec` and a provider | Cost and reliability | Add caps and retries |
| Model contracts | Issue found | Generator examples; no pinned IDs; Veo conflict | Wrong model | Pin one model |
| Cost and rights controls | Issue found | Prose only | High | Add fields before any run |
| Documentation and tests | Partly run | Deployer tests only; no media tests | Gap | Add offline media tests |

### Findings

| Severity | Location | Impact | Fix | Confidence |
|---|---|---|---|---|
| High | `.manus/` (not ignored) | Token-shaped values could be committed | Ignore; decide on revocation | High on ignore status |
| High | Session connectors | Unscoped spend and publishing | Decide the allowed set | High that attached |
| High | Whole repository | No spend cap, approval record, or stop switch | Add before any integration | High |
| Medium | Deployer provider and model arguments | Silent changes to cost, quality, or data handling | Require explicit values (since fixed) | High |
| Medium | Adapter `timeoutSec` default 1800 | No retry or backoff defined | Add limits | High |
| Medium | Rights rules | Prose only; no ledger or consent record | Add manifest and ledger | High |
| Medium | Visual Art Direction skill | Generator examples with none configured | Replace with a pinned choice | High |
| Medium | Shortlist | Retired models; Veo ID conflict | Verify before any plan | Medium |
| Medium | Installer | Remote script piped to a shell in its message; install and audit failures were ignored | Stop on real failures (since fixed) | High |
| Low | All templates | Approver fixed to a single name; no backup | Add a backup approver | High |
| Low | Three roles with web access | Can browse; no publish tool in their toolset | Keep draft-only | Medium |
| Info | Whole repository | No audio, avatar, music, or export path | Scope it or drop it | High |

## 10. Phased plan

| Phase | Impact | Effort | Depends on | Safe test | Rollback |
|---|---|---|---|---|---|
| 0. Decisions | High | Low | Owner | None | Not applicable |
| 1. Protect and scope: ignore secrets folder; disable unapproved connectors | High | Low | Phase 0 | Git status check | Revert the ignore line |
| 2. Specifications: one template set; manifest; ledger; budget fields | Medium | Medium | Phase 1 | Validate sample rows offline | Git revert |
| 3. Offline tooling: cap checker and manifest validator against mocks | Medium | Medium | Phase 2 | Unit tests with mocked responses; no network | Git revert |
| 4. Internal pilot: one model; one internal asset; preview only | Medium | Medium | Approval; cap set | One approved internal job | Revoke key; delete local assets; disable runner |
| 5. Client pilot | Medium | High | Legal review | Client-approved brief | Stop switch |

## 11. Uncertainties and decisions

**Not read:** the hidden session folders (deliberately); `archive/`; `manus-slides/`; the `SOUL.md` files; the 38 `AGENTS.md` files (searched, not read); the Hermes configuration outside the repository; the Paperclip instance.

**Decisions only the owner can make:**
1. Whether to revoke and delete the `.manus/` contents.
2. Which session connectors, if any, may touch client work.
3. Pilot provider: a single gateway or a direct vendor API.
4. Monthly and per-job cap amounts.
5. Named approver and backup approver.
6. Whether any real-person likeness or voice is ever in scope.
7. Who publishes: a person only.
8. Retention period for generated assets and their sources.
9. Who performs legal and contract review.
