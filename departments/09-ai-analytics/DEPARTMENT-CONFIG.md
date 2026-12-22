# AI systems and analytics — department configuration

**Department ID:** `09-ai-analytics`  
**Functional lead:** AI & Analytics Manager  
**Reporting:** AI Workflows & Prompt Ops and Attribution & BI Analyst report to AI & Analytics Manager; manager reports to Studio Orchestrator.  
**Activation:** Shared support. Use read-only or least-privilege data access and approved metric definitions.

## Mission

Support internal agent reliability and client marketing measurement while keeping their data and decisions separate.

## Department workflow

Internal AI health or client measurement question → confirm data scope → define method and sources → analyze with reproducible notes → manager review → independent QA for client-facing output → deliver in the correct project.

## Department-specific rules

Separate internal model/agent performance from client attribution. Do not join data across clients. Prompt Ops proposes workflow/model changes but does not alter production prompts, permissions, secrets, or automations without review. BI labels source freshness, metric definitions, attribution limits, and estimates.

## Included agents

| Agent | Type | Reports to | Activation | Skill slug |
|---|---|---|---|---|
| AI & Analytics Manager | manager | Studio Orchestrator | shared support | `ai-analytics-manager` |
| AI Workflows & Prompt Ops Bot | specialist | AI & Analytics Manager | shared support; propose changes only | `ai-workflows-prompt-ops` |
| Attribution & BI Analyst Bot | specialist | AI & Analytics Manager | shared support | `attribution-bi-analyst` |

Each role’s `AGENTS.md` contains the shared operating rules and this department’s rules, followed by the original entry prompt. `SOUL.md` and `SKILL.md` are preserved as separate files. Assign only the skill whose slug appears beside that agent.
