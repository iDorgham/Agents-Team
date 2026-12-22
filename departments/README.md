# MediaBubble department configuration export

This export splits the master manual into ten department packages. It contains the current 38 roles as separate Paperclip/Hermes entry files, supporting SOUL files, and matching Paperclip company skills. The original source package and master manual were not modified.

## Structure

Each role owns its handoff under `skills/<slug>/templates/`. Use the [handoff contract](../docs/02-skills-and-templates/HANDOFF-CONTRACT.md) and keep inline examples and reference copies synchronized. From the project root run `python scripts/validate-department-packages.py` before packaging. This local check makes no network requests.

Each department folder contains `DEPARTMENT-CONFIG.md`, `department.json`, `roles/<agent-slug>/AGENTS.md`, `roles/<agent-slug>/SOUL.md`, and `skills/<skill-slug>/SKILL.md`. A compact department-specific operating overlay and the shared operating rules are prepended to each exported AGENTS file. Original SOUL and SKILL file content is preserved. The role metadata includes manager, reporting line, activation guidance, and skill slug.

The JSON files are planning/index configuration, not a Paperclip API import payload. Use Paperclip’s company Skills library to import the `skills/` folders, create agents in reporting order, use each role’s `AGENTS.md` and `SOUL.md`, and assign only the matching skill. Paperclip’s built-in `hermes_local` adapter remains the runtime target.

## Setup sequence

1. **Improvements:** Review the shared operating rules and the department-specific handoffs.
2. **Settings:** Configure client projects, one human approval owner, budgets, and least-privilege tool access in Paperclip.
3. **Backend:** Configure Paperclip and Hermes; test `hermes_local`. Keep T3 Code in its separate engineering workspace.
4. **Marketing:** Create the foundation roles and Search pilot first, then activate departments only for approved client scope.
5. **Delivery:** Run department smoke tests, independent QA, and human execution gates before enabling client-facing actions.

## Notes

- The full target roster is not a day-one launch list. Follow activation guidance and the department entry criteria.
- Exact external approvals do not automatically grant an agent execution access. A named human executes during the pilot.
- The Search Growth Manager reports functionally to the Studio Orchestrator. Client Delivery owns project scope and deadlines.
- The Search reporting coordinator remains in the Search package during the Search pilot; move it to shared Client Delivery only after recurring cross-department reporting is recorded in Paperclip.
- Optional production, channel-operation, marketing-operations, legal/privacy/security, and commercial capabilities are documented in `EXPANSION-CAPABILITIES.md`; they are not additional agent roles in this export.

