# Motion & Video Production Spec — [Client] / [Video Title]

```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: "MVD-SPEC-001"
  version: "v1.0"
  owner: "motion-video-design"
  next_owner: "design-lead"
  status: "draft" # draft | proposed | in_review | needs_changes | approved | blocked
  script_ref: "[Content & Script Studio Draft ID]"
  approver: "Dorgham"
  approval_required: true
  provider: "[pinned provider; required before any paid run]"
  model_id: "[pinned model ID; required before any paid run]"
  approval_id: "[named human approval ID, or none]"
  likeness_present: false  # must stay false in the pilot
  evidence_source_ref: ""
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

## 1. Video Overview & Technical Delivery Settings
- **Target Platform(s) & Aspect Ratios:** [e.g., `9:16` Reels/TikTok `1080x1920`, `16:9` YouTube `1920x1080`]
- **Total Target Runtime:** [e.g., `30s` — beat durations must sum exactly to total]
- **Frame Rate / Codec / Audio:** [e.g., `30fps`, H.264 MP4, `-14 LUFS` stereo]
- **Production Route:** [HyperFrames HTML-to-MP4 / Human Editor / Approved AI B-roll]

## 2. Beat-by-Beat Scene Table
| Beat | Timecode | Duration | Visual / Shot / Motion Direction | On-Screen Text / Caption Overlay | Audio / VO / SFX | Transition Out |
|---|---|---|---|---|---|---|
| 01 Hook | `00:00–00:03` | `3s` | | | | |
| 02 Problem | `00:03–00:10` | `7s` | | | | |
| 03 Solution | `00:10–00:24` | `14s` | | | | |
| 04 CTA | `00:24–00:30` | `6s` | | | | |

## 3. Captions, Safe Zones & Accessibility
- **Caption Style:** High-contrast overlay (`≥4.5:1`), max 2 lines, never covered by platform UI (keep bottom `25%` and right `15%` clear on `9:16`).
- **Sound-Off Comprehension:** Confirm message is fully understandable with audio muted.

## 4. Source Assets, Rights & Approvals
| Asset / Track | Type | Source / ID | Rights Status (`cleared` / `needs_license` / `illustrative_only`) |
|---|---|---|---|
| [Footage / Music / VO] | | | |

- **Claim Alignment Check:** Confirm visuals do not imply unverified results.
- **Execution Gate:** Spec only — requires exact human approval before paid generation, rendering spend, or publication.
- **rights_status per source:** `cleared` | `needs_license` | `illustrative_only` (one row per reference or asset, with an evidence reference).
- **Likeness and voice:** `likeness_present` must be false in the pilot; voice or avatar work needs a consent record first.

## Shot list reference
Record script version, frame IDs, timing total, continuity review and rights blockers. Any narration or voice direction is out of pilot scope.
