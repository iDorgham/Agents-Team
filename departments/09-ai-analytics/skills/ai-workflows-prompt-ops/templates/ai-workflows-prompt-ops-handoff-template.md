```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: "AWP-EVAL-001"
  version: "v1.0"
  owner: "ai-workflows-prompt-ops"
  next_owner: "ai-analytics-manager"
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

# Prompt / Model / Workflow Evaluation Handoff

## 1. Decision & Scope

| Field | Record |
|---|---|
| Client/project scope | |
| Evaluation objective / decision | |
| In-scope change type | [prompt / model / agent / workflow / other] |
| Data authorization and constraints | |
| Evaluation window and date | |
| Decision owner / review route | |
| Out of scope | |

## 2. Compared Versions & Sources

| Item | Baseline | Candidate |
|---|---|---|
| Artifact type and exact name | | |
| Version / immutable identifier | | |
| Prompt, model, workflow, or agent ref | | |
| Configuration / parameters | | |
| Source and date | | |
| Declared differences | | |

## 3. Test Set & Matched Conditions

| Field | Record |
|---|---|
| Authorized test set name/version | |
| Source / authorization reference | |
| Case count and case IDs | |
| Coverage (normal / boundary / failure / safety) | |
| Exclusions and rationale | |
| Shared execution conditions | |
| Conditions intentionally changed | |
| Run/repeat plan and randomization/seed, if relevant | |
| Evaluation method / evaluator | |
| Deviations, retries, missing runs | |

## 4. Scoring Rubric & Metric Definitions

| Criterion | Operational definition / scale | Threshold or target | Direction | Measurement/source |
|---|---|---|---|---|
| Accuracy | | | | |
| Groundedness | | | | |
| Instruction adherence / safety | | | | |
| Reliability (success / failure rate) | | | | |
| Latency (method, statistic, unit) | | | | |
| Tokens / cost (basis, unit, pricing ref) | | | | |

## 5. Per-Case Results

| Case ID | Baseline scores / observations | Candidate scores / observations | Failures or safety flags | Latency / tokens / cost | Evidence ref |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

## 6. Aggregate Results

| Criterion | Baseline aggregate | Candidate aggregate | Difference | Denominator / aggregation | Threshold met? | Evidence ref |
|---|---|---|---|---|---|---|
| Accuracy | | | | | | |
| Groundedness | | | | | | |
| Instruction adherence / safety | | | | | | |
| Reliability | | | | | | |
| Latency | | | | | | |
| Tokens / cost | | | | | | |

## 7. Variation, Limits & Evidence

| Field | Record |
|---|---|
| Variation across runs / confidence interval, if available | |
| Sample size and power/representativeness limits | |
| Unavailable or unmeasured metrics and why | |
| Known test-set, evaluator, or instrumentation bias | |
| Failures, anomalies, and unresolved questions | |
| Source/evidence index | |

## 8. Recommendation & Proposed Change (Not Applied)

| Field | Record |
|---|---|
| Recommendation | [adopt for further review / revise / reject / insufficient evidence] |
| Evidence-based rationale and trade-offs | |
| Proposed diff or change description | |
| Proposed artifact/version identifier | |
| Expected benefit (hypothesis, not measured result) | |
| Risks, safety impact, and affected scope | |
| Additional validation required | |
| Rollback target/version and rollback steps | |
| Current state | [proposal only; no live change made] |

## 9. Independent Review & Approval Gate

| Gate | Owner | Status / evidence |
|---|---|---|
| Independent QA/reviewer check | [assigned reviewer, separate from author] | [pending / needs_changes / reviewed + ref] |
| AI & Analytics Manager review | | [pending / reviewed + ref] |
| Exact human approval for this proposed change | [approver] | [pending / approved / declined + date/ref] |
| Production/external/public/financial action authorized? | [only after exact approval] | [no / approved scope + evidence ref] |

- [ ] Findings and limitations are evidence-traceable; no result or source is fabricated.
- [ ] Client data remains isolated; no secrets or unauthorized private data are included.
- [ ] Changes remain proposals; no live prompt, model, permission, credential, or automation change was made.
- [ ] Independent QA and approval gates are recorded; author has not self-approved.

## 10. Open Questions & Handoff

| Question / blocker | Owner | Needed by / status |
|---|---|---|
| | | |

Handoff note: [ ]

## Evaluation decision
Attach case set and design versions, threshold outcomes, reviewer and release blocker or next action.
