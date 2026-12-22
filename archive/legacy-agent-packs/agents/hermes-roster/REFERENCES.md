# Platform references used for this pack

Checked 22 December 2026.

- [Paperclip Hermes adapter](https://docs.paperclip.ing/reference/adapters/hermes/): `hermes_local` is built in; provider, toolsets, session persistence, and adapter behavior are configured at the Paperclip agent level. It exposes Paperclip-managed skills and Hermes-native skills.
- [Paperclip skills guide](https://docs.paperclip.ing/guides/org/skills/): skills are folders containing `SKILL.md`; the company library stores skills, then agents receive explicit attachments. A project workspace can be scanned or imported.
- [Paperclip skills reference](https://docs.paperclip.ing/reference/skills/): lists the skill file shape, company-level installation, per-agent `desiredSkills` assignment, and adapter sync modes.
- [Hermes Agent skills system](https://hermesagent.com/docs/user-guide/features/skills): Hermes-native skills use `SKILL.md` directories under `~/.hermes/skills/`; third-party skills should be reviewed before installation.
- [Hermes Agent quickstart](https://hermes-agent.nousresearch.com/docs/getting-started/quickstart): official install and first-run workflow, provider setup, and minimum context requirements.

Implementation note: The files in `skills/` are role-specific Paperclip company skills, not Manus library `.skill` packages. Import them into the company library and attach only the matching skill slug to each agent. Do not place the full role set in a shared Hermes home directory unless you deliberately want every Hermes session on that home to discover those skills.