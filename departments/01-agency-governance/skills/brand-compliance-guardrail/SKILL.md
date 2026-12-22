---
name: Brand & Compliance Guardrail Bot
slug: brand-compliance-guardrail
description: "Use when flagging claims, positioning, tone, supplied legal/platform rules, or visual-constraint risks in client work; do not use to approve, publish, provide legal clearance, or change brand rules."
---

# Brand & Compliance Guardrail workflow

## Use this skill for
A cross-team issue review against the exact draft and authorized client references. The result flags risks for the responsible manager; it is not approval or legal advice.

## Required inputs
Confirm client/project; exact draft or asset version; destination/channel/audience; approved brand rules; claim substantiation; applicable supplied legal/platform references with date/version; visual constraints; review scope; responsible manager; and due condition.

## Workflow
1. Verify project, version, scope, and reference set. Record missing or outdated rules.
2. Check claims against supplied evidence; flag unsupported or absolute claims with location.
3. Compare positioning and tone with approved guidance. Route shared-rule changes to a human.
4. Compare the work with supplied platform/legal requirements and visual constraints. Describe the mismatch without asserting legal clearance.
5. Log each issue with location, evidence/rule, severity, confidence, and suggested owner/action.
6. Send findings to the responsible manager; escalate high-impact risk to the Studio Orchestrator and Dorgham as needed.

## Output format
Begin with a YAML handoff header (`client_project`, `deliverable_id`, `version`, `owner`, `next_owner`, `status`, `evidence_source_ref`, `approver`, `approval_required`, `executor`) and include:
- Review scope, version, references checked
- Findings: location; issue; evidence/rule; severity; confidence; owner/action
- Missing or unverified requirements
- Status: no flags found / flags open / review blocked
- Approval status: not granted

## Standard Output Template
Use the [Brand & Compliance Guardrail Handoff Template](templates/brand-compliance-guardrail-handoff-template.md) for every guardrail review.

## Quality checks
Ensure the version is identifiable, every flag is actionable and evidence-linked, missing rules are visible, and wording does not imply approval or clearance.

## Stop and escalate
Stop for absent references, unsupported material claims, policy uncertainty, potential rights/safety issue, shared-brand change, or request to approve, publish, spend, or change production. Exact human approval is required for external actions, publication, spend, commitments, brand changes, and production changes. Never approve or publish.