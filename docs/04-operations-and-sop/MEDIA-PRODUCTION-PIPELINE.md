# Media Production Pipeline (proposed)

**Status:** proposed. Nothing in this document is configured, connected or approved for use. No provider, model, or key is pinned in the repository.
**Owner:** Studio Orchestrator (process); Design Lead (creative packets); Dorgham (approvals).
**Related:** [Project audit, 22 Dec 2026](PROJECT-AUDIT-2026-12-22.md) · [Deployment setup](PAPERCLIP-DEPARTMENT-DEPLOYMENT-SETUP.md)

## 1. Principles

- A human approves every paid run, every external generation, every publication, and every client commitment.
- Judgement lives in agents (briefs, prompts, scripts, QA). Orchestration, cost checks, checksums and ledgers are deterministic code. Consent, approvals and publishing stay with humans.
- One client per project folder and per job. No client material in shared prompts, role files, or receipts.
- Pilot scope: no real-person likeness, no voice cloning, no avatars, no automatic publishing.

## 2. Stage map

### Offline preparation

Use the [image packet](../../departments/05-branding-design/skills/visual-art-direction/templates/image-prompt-packet-template.md) and [shot list](../../departments/05-branding-design/skills/motion-video-design/templates/video-shot-list-template.md) for the selected concept. Match the script version and asset IDs before review.

1. Prepare a [rights record](../02-skills-and-templates/media/rights-record-template.md) for every input before approval. Only cleared sources within scope may advance. Recheck the outputs at stage 8.
2. Draft the [job specification](../02-skills-and-templates/media/media-job-spec-template.md). Leave unverified provider, pricing or approval fields unset and the job blocked. No submissions are part of this workflow.
3. Reserve the [asset manifest](../02-skills-and-templates/media/asset-manifest-template.md) for a future authorized output. Keep job, creative and publication approvals separate.

These forms document decisions. There is no automated enforcement or generation service here.

| Stage | Owner | Input | Output | Status |
|---|---|---|---|---|
| 1. Brief intake | Client Delivery Manager | Client brief | `media_brief` | Proposed (form) |
| 2. Concept and direction | Creative Brand Director, Visual Art Direction | `media_brief` | Visual packet | Configured in skills |
| 3. Script and storyboard | Content & Script Studio, Motion/Video Design | Approved brief | Script, motion spec | Configured in skills |
| 4. Prompt packet | Visual Art Direction | Visual packet | Prompt with negative constraints | Configured in skills |
| 5. Job approval | Named human approver | Job spec with estimate and cap | `approval_id` | Proposed |
| 6. Generation | Job runner (deterministic) | Approved job spec | `asset_manifest` rows | Not built |
| 7. Edit and assembly | Human editor | Approved assets, motion spec | Export with version | Human process |
| 8. Rights ledger | Rights ledger (deterministic); Brand & Compliance reviews | Manifest rows | Ledger rows | Proposed |
| 9. QA review | Independent QA Reviewer | Manifest, spec | Review: pass or needs changes | Configured in skills |
| 10. Creative approval, then publish approval | Named human approver | Reviewed export | Two separate approval IDs | Proposed |
| 11. Publication | Human (Content & Social) | Approved export | Live post | Human process |

Revision cap: two `needs_changes` results from Brand & Compliance or QA stop autonomous revision and escalate to the department manager and Dorgham (already in each role's rules).

## 3. Job spec (`media_job_spec`, proposed)

| Key | Required | Rule |
|---|---|---|
| `job_id` | yes | Unique per run |
| `client_project` | yes | One client per job |
| `approval_id` | yes for paid or external jobs | Refuse to run without it |
| `provider` | yes | Pinned name; `auto` is refused |
| `model_id` | yes | Pinned model ID |
| `modality` | yes | `image`, `video` or `audio` |
| `estimate_usd` | yes | Estimate before submit |
| `cap_usd` | yes | Must be at least `estimate_usd` |
| `idempotency_key` | yes | Reused on retry; prevents double billing |
| `source_refs[]` | when client assets are used | Each has a `rights_status` |
| `rights_status` (per source) | yes | `cleared`, `needs_license` or `illustrative_only` |
| `likeness_present` | yes | Boolean; must be `false` in the pilot |

## 4. Asset manifest row (`asset_manifest`, proposed)

`asset_id`, `job_id`, `provider_job_id`, `model_id`, `cost_actual_usd`, `checksum_sha256`, `storage_uri`, `expires_at` (provider links expire; download before this time), `retention_until`, `rights_status`, `approval_id`, `qa_status`.

Provider links may expire within minutes or days, so download and checksum each output immediately, then store it under `client/project/asset/version`.

## 5. Cost and rate-limit policy (proposed values to be set by the owner)

| Limit | Scope | Default action | Escalation |
|---|---|---|---|
| Estimated cost cap | Each job | Block if the estimate exceeds the cap | Named approver |
| Monthly budget | Each client | Warn at 80%; hard stop at 100% | Owner raises it |
| Preview before final | Each job | Previews by default | Final needs approval |
| Multi-variant or long video | Each job | Estimate and approval first | Approver |
| Concurrency | Each provider | Queue beyond 2 concurrent jobs | Ops owner |
| Retries | 429, 5xx, timeouts | Backoff with jitter; honour `Retry-After`; maximum 3; check job status before any paid retry | Ops owner |
| Fallback model | Any change | No silent switch; approval if cost, quality, data or rights differ | Approver |
| Stop switch | Global and per client | Disable the key or the tool | Owner |

Vendor rate limits and prices are not verified here. Check current vendor pages before setting numbers.

## 6. Rights and consent

| Asset or activity | Evidence required | Pilot rule |
|---|---|---|
| Client brand assets | Written permission for generated or edited use | Allowed with a ledger row |
| Stock footage, music, fonts | Licence receipt (territory, term, media) | Allowed with a ledger row |
| Real people in generated media | Signed release | Not allowed in the pilot |
| Voice cloning, narration | Consent record | Not allowed in the pilot |
| Avatars or talking heads | Consent record | Not allowed in the pilot |
| Generated outputs | Vendor terms for the account tier | Legal and contract review required before client use |
| Client inputs used for training | Vendor data policy | Legal and contract review required |
| Disclosures and labels | Per-platform rules | Checked at publication, by a human |

## 7. Model shortlist status

No model is approved. The 22 December audit recorded four models already past their shutdown dates (Imagen 4, Veo 3.1 previews, Sora 2, GPT Image 1). Any plan must re-check the current model list and terms before pinning an ID.

## 8. Pilot gates (in order)

1. Owner sets the monthly and per-job caps, names the approver and a backup.
2. Owner decides which session-attached connectors, if any, may touch client work.
3. Legal or contract review of the chosen vendor's terms for the account tier.
4. Offline tests pass with mocked provider responses (no network).
5. One internal job, preview only, with an approval ID.
6. Only then: a client pilot, with a signed brief and the rights ledger complete.

## 9. Rollback

Revoke the key; disable the runner; delete local assets for the job; remove the job's rows from the ledger only after they are archived. Revert documentation changes with git.

## 10. Open decisions

- Vendor (one gateway or one direct API).
- Monthly and per-job cap amounts.
- Named approver and backup.
- Retention period for generated assets and their source references.
- Who performs legal and contract review.
- Whether any real-person likeness or voice work is ever in scope.
