# DevOps / AI Integration Plan & Handoff — [Client] / [Deliverable]

```yaml
handoff:
  client_project: "[Client — Project Name]"
  deliverable_id: "DAI-PLAN-001"
  version: "v1.0"
  owner: "devops-ai-integration"
  next_owner: "[Product & Engineering Lead / named role]"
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

## 1. Scope & Environment

| Field | Value |
|---|---|
| Objective and in-scope deliverable | |
| Client/project | |
| Environment(s) and classification (dev/test/staging/production) | |
| Environment owner / operational contact | |
| In scope | |
| Out of scope | |
| Authorized read-only checks | |
| Data sensitivity / retention constraints | |
| Source authority and evidence references | |
| Assumptions / unknowns | |

## 2. Architecture & Data Flow

| Component / interface | Current or proposed | Data in → processing → data out | Destination / retention | Evidence or assumption | Owner |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

| Dependency / service | Purpose | Direction and protocol | Failure impact | Source / status |
|---|---|---|---|---|
| | | | | |

## 3. Mutation Boundary & Trust

### Permitted operations (explicitly authorized)

| Operation | Scope / environment | Authorization source | Limit / expiry |
|---|---|---|---|
| [None unless explicitly authorized; read-only by default] | | | |

### Proposed or blocked mutations (not authorization to act)

| Exact proposed action | Target / environment | Impact / blast radius | Prerequisites | Exact approval required from | Status |
|---|---|---|---|---|---|
| | | | | | proposed |

### Trust boundaries

| Boundary / actor | Data or control crossing boundary | Threat / untrusted input | Required control | Evidence / open question |
|---|---|---|---|---|
| | | | | |

## 4. Privacy & Security

| Area | Required control / decision | Evidence or source | Owner | Status / gap |
|---|---|---|---|---|
| Data minimization and classification | | | | |
| Provider disclosure / processing location | | | | |
| Authentication and least privilege (no credential values) | | | | |
| Encryption / transport | | | | |
| Logging, redaction, and retention | | | | |
| Compliance / legal review | | | | |
| Abuse, prompt injection, or data-exfiltration risk | | | | |

**Secrets check:** No secret values, tokens, passwords, private keys, or credential-bearing URLs included. `[ ] verified`

## 5. Validation & Observability

### Validation plan

| Check / test | Environment | Pass criterion | Evidence to capture | Owner | Approval / prerequisite |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

### Observability plan

| Signal / metric / log | Threshold or expected range | Alert / dashboard destination | Redaction / retention | On-call owner | Source / assumption |
|---|---|---|---|---|---|
| | | | | | |

## 6. Failure, Fallback & Recovery

| Failure mode / trigger | User or system impact | Detection | Fallback / containment | Recovery or rollback step | Responsible owner |
|---|---|---|---|---|---|
| | | | | | |

**Rollback prerequisites and limitations:** [Dependencies, data reversibility, backup/restore evidence, window, or unknowns]

**Rollback / containment owner:** [Name / role]

## 7. Cost & Latency Estimates

| Service / workload | Estimate and unit | Method / assumptions | Source reference and date | Confidence / unknowns |
|---|---|---|---|---|
| | | | | |

If no defensible source or workload basis is available, state `unknown` and list the measurement needed: [ ]

## 8. Approval Gates & Handoff

| Exact action requiring approval | Environment / scope | Risk or consequence | Named approver | Required evidence / approval reference | Status (blocked until approved) |
|---|---|---|---|---|---|
| External/public action or provider disclosure | | | | | |
| Financial commitment / spend | | | | | |
| Credential, permission, or automation change | | | | | |
| Infrastructure mutation, merge, or production action | | | | | |
| Other | | | | | |

| Handoff field | Value |
|---|---|
| Next owner and requested decision | |
| Independent QA reviewer / review status | |
| Independent reviewer / review status | |
| Open questions and required evidence | |
| Approval owner and exact approval scope | |
| Proposed next step (no execution implied) | |

## 9. Quality & Governance Check

- [ ] Client/project isolation and environment ownership confirmed.
- [ ] Evidence, assumptions, proposals, and unknowns are labeled; no fabricated evidence or estimates.
- [ ] Permitted operations are separated from proposed/unapproved mutations.
- [ ] Data flow, trust boundaries, privacy/security, and provider disclosure are addressed.
- [ ] Validation criteria, observability, failure/fallback, and rollback/containment have owners.
- [ ] Cost/latency values are sourced, or explicitly marked unknown.
- [ ] No secrets are present.
- [ ] Exact human approvals are recorded for the exact action before any external/public, financial, credential, permission, automation, infrastructure, merge, or production action.
- [ ] Independent QA and reviewer roles are preserved; their approval is not presumed.

**Decision / status:** `[draft | proposed | in_review | needs_changes | approved | blocked]`

**Prepared by / date:** [ ]

**Approval evidence reference (if applicable):** [ ]

## AI-service design reference
Record assessment version, interface contract, acceptance checks, fallback owner and release prerequisites.
