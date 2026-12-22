# Sources and operating facts

Research captured 2026-12-22. This file records the evidence behind the team's core guardrails; agents should re-check current official documentation when a task depends on changing product behavior.

## Google Search Central

- **AI features and your website:** <https://developers.google.com/search/docs/appearance/ai-features>
  - Google says its generative Search features use its core Search ranking/quality systems; ordinary SEO best practices remain relevant.
  - Eligibility includes being indexed and eligible for a Search snippet, and the site must be included in Search generative AI features in Search Console. Eligibility does not guarantee crawling, indexing, or serving.
  - **Search Console generative-AI feature control:** <https://support.google.com/webmasters/answer/16908024>
    - Verify the setting only through authorized, read-only access. If the property is excluded, report that status and its eligibility implication; do not change the setting without client approval.
  - Google says no special AI-only markup/files, `llms.txt`, content chunking, or rewriting solely for AI is required for Google Search AI features. Structured data remains part of normal SEO/rich-result eligibility, not a special AI visibility guarantee.
  - Google recommends useful, original, accurate, people-first content and warns against scaled content produced primarily to manipulate rankings or generative responses.
- **Helpful, reliable, people-first content:** <https://developers.google.com/search/docs/fundamentals/creating-helpful-content>
  - Evaluate originality, completeness, evidence, expertise, trust, clarity, author context, and whether the content satisfies its intended audience. E-E-A-T is a useful quality concept, not itself a single ranking factor.

## Paperclip and Hermes

- **Paperclip Agents API:** <https://docs.paperclip.ing/reference/api/agents/>
  - Agent creation is company-scoped; the documented `POST /api/companies/{companyId}/agents` route requires permission. Instruction bundles can include `AGENTS.md` plus additional files, with an optional entry file. The documented pattern is to use `AGENTS.md` as the entry point; this package explicitly directs it to read `SOUL.md`.
  - Agent lifecycle and adapter tests matter; do not assume an agent is ready simply because a configuration was submitted. Heartbeat is disabled by default on create in the documented API.
- **Paperclip Hermes adapter:** <https://docs.paperclip.ing/reference/adapters/hermes/>
  - `hermes_local` runs Hermes on the Paperclip machine and can use its configured provider, toolsets, persistent sessions, and skills. Verify installation, sign-in/provider configuration, permissions, and actual available tools on the target Paperclip host.

## Local project guidance used

- Existing `recommended-agent-setup.md` in the project recommends Paperclip as the work board, Hermes as an agent runtime, T3 Code for code production, a separate Client Delivery Manager, and independent human approval for public/external actions. Its earlier recommendation was to start with few agents and expand only after a pilot.
- Existing `ai-seo` skill references distinguish being cited from being named or recommended, and recommend repeatable/versioned prompt cohorts with sample sizes. This package applies those as measurement guardrails, not as a promise of ranking outcomes.
- Existing `seo-audit` and `content-gap-analysis` skills require evidence-led reports, clear source and estimate labels, audience/business relevance, and explicit disclosure of missing datasets.
