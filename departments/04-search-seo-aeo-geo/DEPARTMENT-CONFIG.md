# Search, SEO, AEO, and GEO — department configuration

**Department ID:** `04-search-seo-aeo-geo`  
**Functional lead:** Search Growth Manager  
**Reporting:** Search Growth Manager reports functionally to Studio Orchestrator. Client Delivery controls client scope and deadlines. Client Reporting & Delivery Coordinator stays with Search during the pilot.  
**Activation:** Existing Search pilot. Use the original Search package and its test cases.

## Mission

Audit organic visibility, technical readiness, answer-engine visibility, content gaps, and Search reporting.

## Department workflow

Approved Search scope → organic/technical/AEO-GEO/content analysis → evidence-led priorities → page/content briefs → manager review → independent QA → client report under Search manager → Client Delivery handoff.

## Department-specific rules

Separate sampled SERP competitors from category research. Record source, date, query/test method, and market for visibility claims. Do not guarantee ranking, traffic, citations, or answer-engine inclusion. Move the reporting coordinator to shared Client Delivery only when cross-department reporting is recurring and the change is recorded in Paperclip.

## Included agents

| Agent | Type | Reports to | Activation | Skill slug |
|---|---|---|---|---|
| Search Growth Manager | manager | Studio Orchestrator (functional reporting); Client Delivery Manager coordinates client scope and deadlines | search-pilot | `search-growth-manager` |
| Organic Search Auditor & Analyst | specialist | Search Growth Manager | search-pilot | `organic-search-analyst` |
| Technical SEO & Site Readiness Auditor | specialist | Search Growth Manager | search-pilot | `technical-search-specialist` |
| AEO/GEO Visibility Auditor | specialist | Search Growth Manager | search-pilot | `ai-visibility-analyst` |
| Content Gap & On-Page Strategist | specialist | Search Growth Manager | search-pilot | `search-content-strategist` |
| Client Reporting & Delivery Coordinator | specialist | Search Growth Manager during Search pilot; transition to Client Delivery Manager only when shared reporting becomes recurring | search-pilot | `client-reporting-delivery-coordinator` |

Each role’s `AGENTS.md` contains the shared operating rules and this department’s rules, followed by the original entry prompt. `SOUL.md` and `SKILL.md` are preserved as separate files. Assign only the skill whose slug appears beside that agent.
