# Optional client-service specialists — department configuration

**Department ID:** `10-optional-services`  
**Functional lead:** Functional oversight by Studio Orchestrator until recurring demand justifies a manager.  
**Reporting:** Current optional specialists report to Studio Orchestrator; coordinate with Client Delivery for project scope and deadlines.  
**Activation:** On demand. Do not create a persistent department solely because a specialist exists in the target roster.

## Mission

Provide trigger-based CRO, lifecycle/CRM, and localization support when the approved client scope requires it.

## Department workflow

Client scope trigger → CRO hypothesis / CRM cohort plan / localization brief → authorized source review → draft or implementation proposal → specialist checks → human approval → authorized human execution.

## Department-specific rules

CRO plans experiments but does not change live pages without approval. Lifecycle plans sequences but does not send or activate automations. Localization flags cultural, dialect, and RTL needs; native or qualified review may be required before public release.

## Included agents

| Agent | Type | Reports to | Activation | Skill slug |
|---|---|---|---|---|
| CRO & Web Ops Bot | specialist | Studio Orchestrator | on-demand | `cro-web-ops` |
| Lifecycle / CRM Bot | specialist | Studio Orchestrator | on-demand | `lifecycle-crm` |
| Localization Bot | specialist | Studio Orchestrator | on-demand | `localization` |

Each role’s `AGENTS.md` contains the shared operating rules and this department’s rules, followed by the original entry prompt. `SOUL.md` and `SKILL.md` are preserved as separate files. Assign only the skill whose slug appears beside that agent.
