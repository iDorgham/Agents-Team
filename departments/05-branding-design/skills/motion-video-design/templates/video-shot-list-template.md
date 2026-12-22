```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: ""
  version: "v1.0"
  owner: "motion-video-design"
  next_owner: ""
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

# Video storyboard and shot list

Draft only. Record concept, script version, asset ID, channel, frame rate, total seconds, output dimensions, aspect ratios and export format. Link one approved storyboard reference per boundary.

| Shot ID | Start frame ref | End frame ref | Camera path | Subject movement | Continuity into next shot | Transition |
|---|---|---|---|---|---|---|
| | | | | | | |

| Shot ID | Caption text and timing | Audio cue and rights ID | Safe zone | Accept if | Reject if |
|---|---|---|---|---|---|
| | | | | | |

| Source ID | rights_status | Evidence and permitted use | Expiry | Reviewer | Blocker |
|---|---|---|---|---|---|
| | | | | | |

Use cleared inputs only. Stop when evidence is absent, a subject changes identity or narration, likeness, avatars or voice cloning are requested. Plan captions and licensed non-voice cues only.

## Synthetic 15-second lamp sequence

Use seconds with inclusive starts and exclusive ends. Replace example rows for each new brief. The blue finish and circular base stay fixed.

Timing example

| Shot ID | Start | End | Duration | Action | Continuity check |
|---|---|---|---|---|---|
| S01 | 0 | 3 | 3 | Push toward unlit lamp | End with switch visible |
| S02 | 3 | 10 | 7 | Locked camera as light fades up | Match switch and desk position |
| S03 | 10 | 15 | 5 | Pull back for closing caption | Keep light steady and leave copy space |

Confirm no unintended gaps or overlap. Reconcile the sum to runtime and account for transition handles separately. Reject flicker, geometry drift, clipped captions or unsupported claims. Record editor, QA reviewer, open risks and required human decisions.
