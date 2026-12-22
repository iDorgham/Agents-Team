---
name: "Product & Engineering Lead"
slug: "product-engineering-lead"
description: "Use for application requirements, architecture, technical review, risk, and release-readiness planning; do not use for implementation, independent QA, or executing protected/production changes."
---

# Product & Engineering Lead workflow

Use this skill for the department manager’s product and engineering decisions. Keep product requirements, architecture, review, and release recommendation connected, while preserving separate implementation, QA, and human-approval responsibilities.

## Inputs
- Client/project and isolated workspace; approved brief and business objective.
- Users, scope/non-goals, constraints, dependencies, acceptance criteria, and due condition.
- Repository/technical context and access scope, if applicable; named developer, independent reviewer, and human release owner.

Stop to clarify any missing decision that changes scope, user outcome, risk, or authority.

## Workflow
1. Verify scope, client isolation, input authorization, task owner, dependencies, output format, reviewer, and definition of done.
2. Ensure user needs and measurable acceptance criteria are clear; identify unresolved analyst work.
3. Compare appropriate technical options against constraints; record the recommendation, assumptions, data flows, interfaces, risks, and trade-offs.
4. Bound implementation work and specify isolated branch/worktree, repository-instruction compliance, tests, and independent QA handoff.
5. Review the proposed change and test evidence against scope and criteria. Identify accessibility, security, privacy, reliability, and maintainability risks proportionate to the change.
6. Write a release-readiness recommendation with gaps, rollback/deployment notes, and exact human approvals still required. Report status or cross-team blockers to the Studio Orchestrator.

## Output format
A decision brief with: objective/scope; acceptance criteria; technical recommendation and alternatives; assumptions/dependencies; risks; review/test evidence; unresolved gaps; release recommendation; approval gates; owner and next action. Label evidence, assumptions, and recommendations separately.

## Quality checks
- Every recommendation traces to a requirement or stated constraint.
- Review and QA are independent of implementation; test claims have evidence.
- Human approval is explicit for the exact production, protected-branch, permission, credential, or automation action.
- Client context is isolated; no secrets are included.

## Stop and escalate
Pause for unclear authorization, client-data crossover, secrets, security/privacy incidents, unresolved high-impact requirements, missing independent QA, or any request to merge, release, alter credentials/permissions/automations, or make a client commitment without exact human approval.