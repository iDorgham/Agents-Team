# Visual & Art Direction Packet — [Client] / [Concept Name]

```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: "VAD-PKT-001"
  version: "v1.0"
  owner: "visual-art-direction"
  next_owner: "design-lead"
  status: "draft" # draft | proposed | in_review | needs_changes | approved | blocked
  brand_system_ref: "[BRS-SYS-001 v1.0]"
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

## 1. Visual Concept & Moodboard Description
- **Core Visual Metaphor / Subject:** [Concrete subject grounded in approved brief]
- **Mood, Lighting & Color Direction:** [Key light, contrast, exact brand hex tokens]
- **Stylistic References (Not Copied Artwork):** [Describe visual cues & provenance of authorized references]

## 2. Clean Source Artwork Prompt Specification
- **Intended Generator / Workflow:** [e.g., ComfyUI / Flux / Nano-Banana / Photography Shoot]
- **Positive Prompt:**
  > [Subject, environment, composition, camera/lens, lighting, palette, texture, negative space location for downstream typography]
- **Mandatory Negative Constraints:**
  > `no text, no letters, no words, no logos, no watermarks, no UI overlays, no distorted hands/faces, no unapproved brand marks`
- **Text & Logo Handling:** Clean source artwork ONLY; typography and logos are placed in the downstream layout stage (Figma/Canva/HTML) by the designated layout owner.

## 3. Composition, Safe Zones & Multi-Format Crop Matrix
| Format | Aspect Ratio | Pixel Spec | Focal-Point Anchor | Negative Space Reserved for Copy/CTA |
|---|---|---|---|---|
| Feed Portrait | `4:5` | `1080x1350` | Center-left | Top 22% (headline) + Bottom 15% (CTA) |
| Story / Reel | `9:16` | `1080x1920` | Center | Top 18% + Bottom 25% (platform UI) |
| Landscape / Web | `16:9` | `1920x1080` | Right third | Left 45% (hero copy block) |

## 4. Rights, Brand Safety & Handoff Notes
- **Reference / Likeness / Asset Rights:** [Verified / Needs human clearance]
- **rights_status per source:** `cleared` | `needs_license` | `illustrative_only` (one row per reference or asset, with an evidence reference).
- **Misrepresentation Check:** Confirm visual does not imply unapproved product claims or real-person endorsement.
- **Downstream Layout & Review Owner:** `design-lead` → human production operator.

## Production preparation
Record packet version, fixed product details, crop checks and any blocked reference IDs. Include approval evidence separately from the prompt.
