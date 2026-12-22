```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: ""
  version: "v1.0"
  owner: "devops-ai-integration"
  next_owner: ""
  status: "proposed" # draft | proposed | in_review | needs_changes | approved | blocked
  source_ref: "[Authorized source/evidence reference(s) and version/date, or unknown]"
  approver: "[Named human approver or unknown]"
  approval_required: true
  evidence_source_ref: ""
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

# AI-service design

Record the chosen decision, use case, key constraints, assumptions and release owner. Mark provider and access Unverified unless supported by recorded evidence.

| Stage and owner | Authorized input | Processing and destination | Output and reviewer | Retention and redaction | Isolation check |
|---|---|---|---|---|---|
| | | | | | |

| Failure signal | User effect | Safe fallback | Retry or stop condition | Rollback step | Owner |
|---|---|---|---|---|---|
| | | | | | |

Cost cap, latency target, usage assumptions, monitoring signals and alerts. Define how missing inputs, unexpected output and exceeded budgets block work.

Hand off the versioned design, synthetic verification cases and open decisions to Engineering and Prompt Ops. Require human review before live processing or release.
