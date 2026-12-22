```yaml
handoff:
  client_project: "[Single client / project]"
  deliverable_id: "ABI-BI-001"
  version: "v1.0"
  owner: "attribution-bi-analyst"
  next_owner: "ai-analytics-manager"
  status: "draft" # draft | proposed | in_review | needs_changes | approved | blocked
  evidence_source_ref: "[Authorized source refs / extract IDs; no secrets]"
  approver: "[Authorized human approver]"
  approval_required: true
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

# Client-Scoped BI Scorecard / Experiment Readout

## 1. Client, project, and reporting scope

| Field | Value |
|---|---|
| Client / project | [ ] |
| Decision question | [ ] |
| Reporting period (start/end; inclusive boundaries) | [ ] |
| Timezone | [ ] |
| Comparison period, if applicable | [ ] |
| Data cut / as-of timestamp | [ ] |
| Scope confirmation (one client only) | [ ] |
| Intended audience / use | [ ] |

## 2. Sources and freshness

| Source ID / name | Client scope confirmed | Authorized owner / authority | Reference and permitted fields | Grain / coverage | Extracted at (timezone) | Freshness / delay | Known gaps |
|---|---|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## 3. Metric and conversion definitions

| Metric / conversion ID | Exact event / definition | Inclusion and exclusion rules | Source(s) | Attribution model / window | Effective dates / version | Definition owner / approval ref |
|---|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## 4. Raw-to-normalized UTM / channel mapping

| Source | Raw `utm_source` | Raw `utm_medium` | Raw `utm_campaign` | Raw channel / value | Normalized channel / campaign | Mapping rule / precedence | Rows affected | Approved mapping ref or review status |
|---|---|---|---|---|---|---|---:|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Raw values retained at: [authorized reference / query / extract]

Unmapped values and handling: [list / count / not available; do not guess]

## 5. Formulas, filters, and denominators

| Metric | Formula | Numerator | Denominator | Filters / exclusions | Unit | Deduplication / identity rule | Source reference |
|---|---|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Conversion event(s): [ ]  
Attribution model and window: [ ]  
Date-boundary and timezone rule: [ ]  
Other assumptions (labelled): [ ]

## 6. Scorecard values

| Metric | Period value | Numerator | Denominator | Unit | Comparison / change | Source ref | Caveat / status (observed, estimated, unavailable) |
|---|---:|---:|---:|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## 7. Data quality and reconciliation checks

| Check | Expected / comparison basis | Observed count or result | Status (pass / issue / unavailable) | Impact / evidence ref | Resolution or escalation |
|---|---|---|---|---|---|
| Missing / null required fields | [ ] | [ ] | [ ] | [ ] | [ ] |
| Duplicate records / conversions | [ ] | [ ] | [ ] | [ ] | [ ] |
| Unmatched records across sources | [ ] | [ ] | [ ] | [ ] | [ ] |
| Unmapped UTM / channel values | [ ] | [ ] | [ ] | [ ] | [ ] |
| Delayed / stale data | [ ] | [ ] | [ ] | [ ] | [ ] |
| Source-total reconciliation | [ ] | [ ] | [ ] | [ ] | [ ] |
| Other (specify) | [ ] | [ ] | [ ] | [ ] | [ ] |

## 8. Attribution and experiment limits

| Item | Specification / finding | Evidence ref / caveat |
|---|---|---|
| Analysis type (descriptive attribution / experiment / other) | [ ] | [ ] |
| Experiment design and assignment unit (if applicable) | [ ] | [ ] |
| Assigned, eligible, and exposed populations | [ ] | [ ] |
| Analysis window and pre-specified method | [ ] | [ ] |
| Contamination, missing exposure, or sample limitations | [ ] | [ ] |
| Attribution model/window limitations | [ ] | [ ] |
| Causal interpretation permitted by design? Why / why not? | [ ] | [ ] |
| Explicit non-causal or other limitations | [ ] | [ ] |

## 9. Reproducibility and evidence

| Calculation / step | Query, transform, or method version | Authorized input ref(s) | Parameters / filters | Reproduction result or reviewer note |
|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] |
| [ ] | [ ] | [ ] | [ ] | [ ] |

Run timestamp / timezone: [ ]  
Output or evidence location (authorized; no credentials or secrets): [ ]  
Independent QA reviewer / review ref: [ ]

## 10. Evidence-bounded conclusion and handoff

| Conclusion / observation | Supporting value(s) and evidence ref(s) | Scope and limitation | Confidence / unresolved question |
|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] |

Next action / owner: [ ]  
Open questions / data needed: [ ]  
Approval status and exact approved action (if any): [ ]

## 11. Governance checks

- [ ] Single-client scope confirmed; no cross-client joins, comparisons, or reused records.
- [ ] Sources and fields authorized; raw values trace to documented normalization rules.
- [ ] Missing, duplicate, unmatched, unmapped, delayed, and reconciliation checks are complete or marked unavailable.
- [ ] Formulas, denominators, period, timezone, conversion definitions, and attribution settings are explicit.
- [ ] Conclusions are evidence-bounded; no unsupported causal claim or fabricated evidence.
- [ ] No secrets or unnecessary sensitive identifiers included.
- [ ] Independent QA/reviewer remains separate from the analyst; approver is an authorized human.
- [ ] Exact human approval is recorded before any external/public, financial, or production action; no such action is implied by this report.
