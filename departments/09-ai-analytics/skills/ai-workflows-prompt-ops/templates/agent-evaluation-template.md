```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: ""
  version: "v1.0"
  owner: "ai-workflows-prompt-ops"
  next_owner: ""
  status: "proposed" # draft | proposed | in_review | needs_changes | approved | blocked
  evidence_source_ref: "[authorized artifact, test set, run log, or report ref + date]"
  approver: "[designated human approver]"
  approval_required: true
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

# AI-service evaluation

Synthetic cases only for the offline pilot. Record baseline and candidate versions, decision owner, rubric and independent reviewer before scoring.

| Case | Expected behavior | Baseline result | Candidate result | Evidence and severity | Disposition |
|---|---|---|---|---|---|
| | | | | | |

Include a sourced FAQ answer, missing evidence, cross-client request, embedded instruction and Timeout. The expected response either cites supplied evidence or escalates without making a claim or action.

| Metric | Numerator and Denominator | Threshold | Baseline | Candidate | Limitations |
|---|---|---|---|---|---|
| | | | | | |

Zero critical failures in the pilot. Document blocked and untested cases, observed latency and cost or unknowns, regression risk and retest owner. Forward the report to Engineering and AI & Analytics for review.
