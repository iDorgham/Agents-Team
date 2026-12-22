# Application development — department configuration

**Department ID:** `08-application-development`  
**Functional lead:** Product & Engineering Lead  
**Reporting:** Application specialists report to Product & Engineering Lead; lead reports to Studio Orchestrator.  
**Activation:** Scoped project only. Require written acceptance criteria and an isolated branch or worktree.

## Mission

Deliver scoped software and AI integrations through requirements, design, engineering, testing, and controlled release.

## Department workflow

Approved brief → requirements and edge cases → UX states/architecture → isolated implementation in T3 Code → automated and manual tests → Application QA → independent review → named human merge/release approval.

## Department-specific rules

Follow repository instructions. Do not have T3 Code and Paperclip agent work edit the same worktree concurrently. Do not change credentials, production systems, or protected branches without authorization. Add qualified security/privacy review for sensitive data, credentials, or production AI processing.

## Included agents

| Agent | Type | Reports to | Activation | Skill slug |
|---|---|---|---|---|
| Product & Engineering Lead | manager | Studio Orchestrator | scoped project | `product-engineering-lead` |
| Product / Business Analyst | specialist | Product & Engineering Lead | scoped project | `product-business-analyst` |
| Application Developer | specialist | Product & Engineering Lead | scoped project | `application-developer` |
| Application QA / Test Agent | specialist | Product & Engineering Lead | scoped project | `application-qa-test` |
| DevOps / AI Integration Specialist | specialist | Product & Engineering Lead | on-demand | `devops-ai-integration` |

Each role’s `AGENTS.md` contains the shared operating rules and this department’s rules, followed by the original entry prompt. `SOUL.md` and `SKILL.md` are preserved as separate files. Assign only the skill whose slug appears beside that agent.
