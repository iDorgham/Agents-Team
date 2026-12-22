```yaml
handoff:
  client_project: "[Client — Project]"
  deliverable_id: "[GOV-QA-001]"
  version: "v1.0"
  owner: "independent-qa-reviewer"
  next_owner: "[accountable-owner or Dorgham]"
  status: "in_review"   # draft | proposed | in_review | needs_changes | approved | executed | blocked
  evidence_source_ref: "[deliverable version + criteria ref and date]"
  approver: "Dorgham"
  approval_required: true
  executor: "none"
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
```

# Independent QA Review Report

## 1. Independence & Scope Check
- **Deliverable / Version:**
- **Author / Accountable Owner:**
- **Reviewer Independence Confirmed:** `yes` *(did not author, edit, direct, or previously approve)*

## 2. Criterion-by-Criterion Verification
| ID | Acceptance Criterion | Result (`pass`/`fail`/`blocked`/`not_tested`) | Evidence / Gap |
|---|---|---|---|
| C1 | | | |

## 3. Scope, Safety & Approval-State Check
- **Client Boundary & Secret Hygiene:**
- **Approval-State Match (exact artifact, destination, audience, timing, budget):**
- **Verdict:** `pass for criteria review` | `rework required` | `blocked` *(not publication or release authorization)*
- **Revision Loop Count:** `1 of 2` *(Escalate to manager and Dorgham if `needs_changes` occurs twice)*
