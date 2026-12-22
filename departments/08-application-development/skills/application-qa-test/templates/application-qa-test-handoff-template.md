# Independent QA Report — [Client / Change]

```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: "QA-REP-001"
  version: "v1.0"
  owner: "application-qa-test"
  next_owner: "[Independent QA reviewer / Product & Engineering Lead]"
  status: "in_review" # draft | in_review | needs_changes | blocked
  evidence_source_ref: "[Build / commit / ticket / test-run / evidence index]"
  approver: "[Named human approver / release owner]"
  approval_required: true
  scope: ""
  assumptions: []
  dependencies: []
  due_condition: ""
  acceptance_criteria: []
  executor: ""
```

## 1. Scope, Independence & Change / Build

| Field | Record |
|---|---|
| Client / project | |
| QA scope | |
| Out of scope | |
| Change summary | |
| Build / version / commit / artifact | |
| Change or requirements reference | |
| Test date / time / timezone | |
| QA operator / role | |
| Implementer (for independence check) | |
| Human decision owner | |
| Independence confirmed? | [yes / no — explain] |

## 2. Criteria-to-Test Matrix

| Criterion ID | Approved criterion / expected behavior | Source reference | Test ID(s) | Result (`pass` / `fail` / `blocked` / `not_tested`) | Evidence reference / gap |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

## 3. Test Environment & Data

| Field | Record |
|---|---|
| Environment / URL or system identifier | |
| Environment authorization reference / limits | |
| App / service build actually tested | |
| OS / browser / device / runtime | |
| Configuration / feature flags relevant to results | |
| Test-data source and safety classification | |
| Data reset / cleanup performed (if authorized) | |
| Baseline / known limitations | |
| Environment or data deviations | |

## 4. Test Execution, Reproduction & Evidence

| Test ID | Criterion ID(s) | Preconditions / test-data reference | Reproducible steps (numbered) | Expected result | Actual result | Status | Evidence reference / timestamp |
|---|---|---|---|---|---|---|---|
| | | | 1.  2.  3. | | | | |
| | | | 1.  2.  3. | | | | |
| | | | 1.  2.  3. | | | | |

### Evidence index

| Evidence ID | Type (log / screenshot / recording / report / other) | Location or source reference | Captured at | Notes / redactions |
|---|---|---|---|---|
| | | | | |
| | | | | |

## 5. Results Summary & Defects

| Result | Count | Notes |
|---|---:|---|
| Pass | | |
| Fail | | |
| Blocked | | |
| Not tested | | |

### Defect [ID] — [Short title]

| Field | Record |
|---|---|
| Related criterion / test ID(s) | |
| Status | [open / needs retest / resolved / unable to reproduce] |
| Severity / confidence | [Project severity scale; if unavailable, mark provisional] |
| Severity rationale | [Impact, reach, likelihood, data/safety impact, and scale reference] |
| Affected users / workflows / data | |
| Workaround or mitigation (if known) | |
| Reproduction environment / build | |
| Evidence reference(s) | |

| Step | Action / input | Expected | Actual |
|---:|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

[Duplicate this defect block for each finding. Record evidence gaps rather than inferring details.]

## 6. Regression, Accessibility & Security Observations

| Area | Check / observation | Result (`pass` / `fail` / `blocked` / `not_tested`) | Scope / method authorized | Evidence / impact / follow-up |
|---|---|---|---|---|
| Regression | | | | |
| Accessibility | | | | |
| Security | | | | |
| Other | | | | |

## 7. Untested Areas & Residual Risk

| Area / criterion | Why not tested / limitation | Potential impact | Residual risk / owner or follow-up |
|---|---|---|---|
| | | | |
| | | | |

- Evidence or environment gaps: [ ]
- Assumptions explicitly made: [ ]
- Known limitations / dependencies: [ ]

## 8. Recommendation for Human Decision Only

- **Recommendation:** [ready_for_human_decision / changes_required / blocked]
- **Basis:** [Key evidence and unresolved findings]
- **Required human decision / follow-up:** [ ]
- **Decision owner:** [ ]
- **QA approval / release authorization:** None — this report is not an approval.
