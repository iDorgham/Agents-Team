# Social Publishing Queue & UTM Hygiene Packet — `DRAFT QUEUE (NOT SCHEDULED LIVE)`

```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: "SPC-QUE-001"
  version: "v1.0"
  owner: "social-publishing-calendar"
  next_owner: "content-social-manager"
  status: "proposed" # draft | proposed | in_review | needs_changes | approved | blocked
  mode: "draft-only" # NEVER live-schedule without exact human approval
  approver: "Dorgham"
  approval_required: true
  evidence_source_ref: ""
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

## 1. Authorized Account & Permission Scope
- **Authorized Channels:** [List channel names & non-secret account handles/IDs only — NEVER include tokens or passwords]
- **Permitted Operation:** `Prepare draft queue packet only (human executes live scheduling/publishing)`

## 2. Draft Publishing Queue Table
| Queue ID | Channel & Handle | Locale | Audience / Geo | Proposed Date, Time & TZ | Approved Copy Ref | Approved Asset Ref (`AST-*`) | Reviewer | Approval State | Missing Fields |
|---|---|---|---|---|---|---|---|---|---|
| `Q-01` | | `en-US` | | `YYYY-MM-DD HH:MM Africa/Cairo` | `CSS-DRF-001 v1.0` | `AST-001 v1.0` | `independent-qa-reviewer` | `unapproved` | |

## 3. UTM Builder & Link Hygiene Verification
**Rule:** Construct UTMs strictly from client/manager-supplied campaign values. Lowercase, hyphen-separated, no spaces or PII.

| Queue ID | Base Destination URL | `utm_source` | `utm_medium` | `utm_campaign` | `utm_content` | Full Verified URL | Link Check (`valid` / `blocked`) |
|---|---|---|---|---|---|---|---|
| `Q-01` | `https://example.com/offer` | `instagram` | `organic-social` | `q1-launch` | `carousel-a` | `https://example.com/offer?utm_source=instagram&utm_medium=organic-social&utm_campaign=q1-launch&utm_content=carousel-a` | |

## 4. Cross-Posting & Localization Check
- **Cross-Post Adaptation Notes:** [Confirm aspect ratios, mentions, and hashtags are adapted per platform]
- **Localization Sign-Off:** [Required native/qualified review status for regional variants]

## 5. Exact Human Approval Block (Required Before Live Execution)
- **Exact Artifact Version:** `SPC-QUE-001 v1.0`
- **Human Approver:** Dorgham (`[ ] Approved` / `[ ] Needs Changes`)
- **Named Human Executor (Pilot):** [Name]

## Campaign linkage when in scope
| Asset ID | Queue ID | Approved version | Due condition | Tracking check | Blocker |
|---|---|---|---|---|---|
| | | | | | |
