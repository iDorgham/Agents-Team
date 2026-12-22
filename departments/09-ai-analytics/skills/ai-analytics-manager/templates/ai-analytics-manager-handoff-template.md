```yaml
handoff:
  client_project: "[Internal — project name OR Client — project name]"
  deliverable_id: "AAM-BRF-001"
  version: "v1.0"
  owner: "ai-analytics-manager"
  next_owner: "studio-orchestrator"
  status: "draft" # draft | proposed | in_review | needs_changes | approved | blocked
  evidence_source_ref: "[Source IDs/links or N/A if not yet available]"
  approver: "[Dorgham / authorized human for the specific action]"
  approval_required: true
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

# Evidence-Led Decision Brief — [Project] / [Deliverable ID]

## 1. Question & Decision

| Field | Entry |
|---|---|
| Decision question | |
| Decision to support | |
| Decision-maker | |
| Intended use | |
| Out of scope | |

## 2. Data Boundary & Period

Select exactly one boundary for this brief. If internal AI performance and client attribution are both requested, create separate briefs and evidence sets; do not join or compare them.

| Field | Entry |
|---|---|
| Boundary | [Internal AI performance / Client attribution] |
| Internal project OR client/project | |
| Authorized workspace/source owner | |
| Reporting period | |
| Timezone | |
| Population/cohort | |
| Comparison baseline | |
| Boundary check (no cross-client or internal/client mixing) | [ ] Confirmed |

### Boundary-specific context

| If Internal AI Performance | Entry |
|---|---|
| System/agent and model or prompt version | |
| Evaluation set / workload / environment | |
| If Client Attribution | Entry |
| Client account and authorized analytics property | |
| Attribution model and lookback window | |
| Conversion events, channels, and UTM scope | |

## 3. Sources & Freshness

| Source ID | Source / location | Authorized by | Data period | Last updated / accessed | Coverage, freshness, or known caveat |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

## 4. Metric Definitions & Method

| Metric | Definition / numerator and denominator | Population / exclusions | Method, attribution settings, or query reference | Period / comparison | Limitations |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

## 5. Findings

| Finding ID | Finding / result | Observed, estimated, or hypothesis | Baseline / comparison | Evidence source ref | Interpretation / caveat |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

## 6. Confidence & Limits

| Finding / question | Confidence [high / medium / low] | Evidence strength and coverage | Limit, uncertainty, or alternative explanation |
|---|---|---|---|
| | | | |

## 7. Evidence References

| Ref ID | Source and exact location (URL, report, query, row, or event range) | Captured/accessed date | Supports or challenges | Integrity / scope notes |
|---|---|---|---|---|
| | | | | |
| | | | | |

## 8. Recommendation & Options

| Option | Recommendation / no-action alternative | Evidence basis | Expected effect (not guaranteed) | Risk / uncertainty | Owner |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

**Decision requested:**

**Causal claim check:** [ ] No causal claim / [ ] Causal evidence and limits cited / [ ] Escalate; evidence insufficient

## 9. Approvals

| Specific action or decision | Approval required? | Authorized approver | Exact scope approved | Status / date / approval reference |
|---|---|---|---|---|
| External/public/financial/client-commitment/production action | Yes | | | |
| Other decision | | | | |

No recommendation, report status, or general approval authorizes an external, public, financial, client-commitment, or production action. Obtain exact human approval before acting.

## 10. Owner & Next Step

| Field | Entry |
|---|---|
| Current owner | |
| Next owner / reviewer | |
| Next step | |
| Dependency or blocker | |
| Due date | |
| Handoff status | |
| Independent QA / Brand & Compliance review reference and outcome | |
