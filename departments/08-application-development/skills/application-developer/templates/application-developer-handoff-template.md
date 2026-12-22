```yaml
handoff:
  client_project: ""
  deliverable_id: ""
  version: "v0.1"
  owner: "application-developer"
  next_owner: ""
  status: "draft" # draft | proposed | in_review | needs_changes | blocked
  source_ref: ""
  evidence_refs: []
  approver: ""
  approval_required: true
  evidence_source_ref: ""
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

# T3 Code Implementation Handoff

## 1. Approved scope and criteria

- **Approval/source reference:**
- **Approved scope:**
- **Out of scope:**

| Criterion ID | Acceptance criterion | Implementation status | Evidence reference / note |
|---|---|---|---|
| | | | |

## 2. Repository and isolation

- **Repository URL/path:**
- **Client/project boundary:**
- **Base branch and revision:**
- **Isolated branch/worktree:**
- **Starting working-tree state:**
- **Isolation verified:** [yes / no — details]

## 3. Changed files

| File path | Change summary | Criterion(s) addressed | Diff/evidence reference |
|---|---|---|---|
| | | | |

## 4. Implementation notes

- **Approach and key decisions:**
- **Limitations or risks:**
- **Dependencies/configuration touched (no secret values):**

## 5. Test and check results

Record only commands actually run. Include the exact command and real result/exit status; attach a log or evidence reference where available.

| Exact command | Environment / revision | Actual result and exit status | Evidence reference |
|---|---|---|---|
| | | | |

## 6. Security and accessibility review

| Review area | What was checked | Result / findings | Evidence or follow-up |
|---|---|---|---|
| Security and privacy | | | |
| Secrets and sensitive data | | | |
| Accessibility | | | |
| Other relevant risk | | | |

- **Self-review only or independent review:**
- **Unresolved findings / owner:**

## 7. Failures and checks not run

| Check or issue | Status (`failed` / `not run` / `blocked`) | Actual details or reason | Follow-up owner |
|---|---|---|---|
| | | | |

## 8. Rollback note

- **Revert/restore approach:**
- **Prerequisites or risks:**
- **Rollback evidence/reference, if applicable:**

## 9. Independent review and next action

- **Independent QA reviewer:**
- **Independent technical reviewer:**
- **Review status:** [not requested / pending / needs changes / complete]
- **Next owner/action:**
- **Merge/deployment status:** Not merged or deployed by Application Developer.

## Handoff safeguards

- [ ] Scope and acceptance criteria trace to an exact approval/source reference.
- [ ] Repository and branch/worktree are isolated to this client project.
- [ ] Changed files and diff/evidence references are listed.
- [ ] Test commands and results reflect only checks actually run; failures and not-run checks have reasons.
- [ ] Security/accessibility review, limitations, and rollback note are recorded.
- [ ] Independent QA/technical review remains with a reviewer other than the implementer.
- [ ] No secret values, invented evidence, merge, deployment, or unapproved external/production action is included.
