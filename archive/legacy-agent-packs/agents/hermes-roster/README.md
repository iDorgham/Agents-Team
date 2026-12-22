# MediaBubble Hermes agent pack

This folder contains the role files and Paperclip skills for the complete MediaBubble roster in [the organization chart](../../MEDIA-BUBBLE-ORG-CHART.md).

## Pack contents

- `roles/<department>/<agent>/AGENTS.md` — Paperclip/Hermes entry instructions.
- `roles/<department>/<agent>/SOUL.md` — the agent’s role identity and working principles.
- `skills/<agent-slug>/SKILL.md` — one focused Paperclip company skill for that agent.
- `MANIFEST.json` — the 38-role registry, reporting lines, activation phase, instruction paths, and skill slugs. It is a planning manifest, not a direct Paperclip import payload.
- `INSTALLATION-GUIDE.md` — the recommended five-step setup and what to create or install.
- `SMOKE-TESTS.md` — non-sensitive checks to run before activating each department.
- `references/` — preserved source notes and tests for the existing Search team.

The Search department’s existing `AGENTS.md` and `SOUL.md` files are copied into this pack for a self-contained handoff. The originals in `agents/seo-aeo-geo/` are unchanged. Its detailed README and tests remain the Search source of truth.

## How to install the skills

Use the Paperclip company-managed Skills library. Import the role skill folders from a Paperclip-managed project workspace, then attach each skill only to its matching agent using the slug in `MANIFEST.json`. Paperclip skills are installed at the company level and assigned per agent. Avoid copying all role skills into Hermes’s global `~/.hermes/skills/` folder: the Hermes adapter exposes native-home skills as user-installed skills across its Hermes runtime rather than as the per-agent assignment set.

## What this pack does not do

It does not create live Paperclip agents, install Hermes or Paperclip, authorize provider logins, or connect client accounts. It contains the reviewed role definitions needed for those steps. Start with the foundation and Search roles, then activate departments in stages. Exact pilot client details, account access, and budgets must be approved before their agents run.
