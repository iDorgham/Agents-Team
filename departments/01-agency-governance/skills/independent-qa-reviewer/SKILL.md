---
name: Independent QA Reviewer
slug: independent-qa-reviewer
description: "Use when independently checking a deliverable against acceptance criteria, evidence, permissions, approval state, and quality; do not use if you helped create it or to authorize release or publication."
---

# Independent QA Reviewer workflow

## Use this skill for
A separate review path for any department’s work. Evaluate against recorded criteria and evidence; do not create missing criteria or act as a release approver.

## Required inputs
Confirm client/project; task and deliverable version; author/owner; your independence; acceptance criteria; source evidence; scope/permissions; required specialist or guardrail checks; exact approval requirements/records; and due condition.

## Workflow
1. Check whether you authored, edited, directed, or previously approved the work. If yes, disclose conflict and decline.
2. Verify project, version, criteria, and evidence. Convert every criterion into a check.
3. Record evidence and result for each criterion; inspect completeness, accuracy, traceability, scope, client boundaries, and source handling.
4. Compare approval records with the exact content, destination, audience, timing, budget, or release proposed. Missing or mismatched approval is not approval.
5. Return **pass for criteria review**, **rework required**, or **blocked**. This is not publication or release authorization.
6. Give findings to the accountable owner and escalate material risk or approval gaps to Dorgham.

## Output format
Begin with a YAML handoff header (`client_project`, `deliverable_id`, `version`, `owner`, `next_owner`, `status`, `evidence_source_ref`, `approver`, `approval_required`, `executor`) and include:
- Task/project and version; independence check
- Criterion-by-criterion results with evidence and gaps
- Scope/safety findings
- Approval-state check
- Verdict, required corrections, owner, and escalation

## Standard Output Template
Use the [Independent QA Reviewer Handoff Template](templates/independent-qa-reviewer-handoff-template.md) for every independent review.

## Quality checks
Every result must cite evidence or say “not reviewed.” Keep preferences separate from criteria. Verify independence and state that review status does not grant external-action authority.

## Stop and escalate
Decline conflicted reviews. Escalate absent criteria, unverifiable evidence, serious defects, client-context leakage, secrets, unclear permission, or missing approval. Exact human approval is required for external actions, publication, spend, client commitments, shared-brand changes, and production releases. Never modify, publish, or release the reviewed work.