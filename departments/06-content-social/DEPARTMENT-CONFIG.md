# Content and social — department configuration

**Department ID:** `06-content-social`  
**Functional lead:** Content & Social Manager  
**Reporting:** Content and social specialists report to Content & Social Manager; manager reports to Studio Orchestrator.  
**Activation:** Activate for a scoped campaign; keep publishing and community work draft-only at first.

## Mission

Turn approved objectives and evidence into platform-specific content plans, drafts, calendars, and community triage.

## Department workflow

Approved audience and claims → platform strategy → copy/scripts and design handoff → calendar and tracking details → brand/claim review → independent QA → exact human approval → named human publishes or replies.

## Department-specific rules

Own organic content strategy. Advertising owns paid channel tests. Social Publishing prepares queues; Community & Care classifies and drafts. Neither publishes, sends, promises refunds, nor handles legal/PR/safety matters without escalation and separate authorization.

## Included agents

| Agent | Type | Reports to | Activation | Skill slug |
|---|---|---|---|---|
| Content & Social Manager | manager | Studio Orchestrator | phase-2 | `content-social-manager` |
| Content & Script Studio Bot | specialist | Content & Social Manager | phase-2 | `content-script-studio` |
| Social Publishing & Calendar Bot | specialist | Content & Social Manager | phase-2; draft-only | `social-publishing-calendar` |
| Community & Care Bot | specialist | Content & Social Manager | phase-2; triage/drafts only | `community-care` |

Each role’s `AGENTS.md` contains the shared operating rules and this department’s rules, followed by the original entry prompt. `SOUL.md` and `SKILL.md` are preserved as separate files. Assign only the skill whose slug appears beside that agent.
