# AGENTS.md — Bots-paperclip (MediaBubble agent team)

These rules apply to work in this repository. They take precedence over the parent workspace `AGENTS.md` where they differ, because this project holds client-facing approval gates the parent rules do not.

## Scope and status

- This is a planning and configuration repository. Nothing here is a live Paperclip, Hermes or provider configuration.
- Do not contact Paperclip, a model provider, or any other service unless the user explicitly asks for that exact action in the current request.
- Do not run live deployments. `scripts/deploy-paperclip-departments.py` and `.ps1` create records in Paperclip only with `--apply` / `-Apply`. Run dry runs or `--live-dry-run` / `-LiveDryRun` first, and only with explicit user instruction.

## Approvals and external actions

- Do not send messages, emails, posts, reports or invitations on anyone's behalf, including the user's, unless the user's current message asks for that exact item.
- Do not spend money, publish content, change live ad or CRM accounts, merge branches, or release production. Draft or propose instead, and name the human who must approve.
- Commit or push only when the user asks. Create a new branch rather than committing to a branch that holds unrelated work.

## Client data and secrets

- Keep each client's files, credentials and context separate. Never mix them into shared prompts, role files or receipts.
- Do not read, print, copy or commit secret values. Files under `.manus/` and `.remember/` may contain session tokens or memory logs: do not open them or quote their contents. Report their location only.
- Keep `.env`, `secrets/`, `clients/` and `scripts/receipts/` out of git (see `.gitignore`).

## Editing role configuration

- Edit active role prompts and skills only inside `departments/`. Treat `archive/` as read-only.
- Shared operating rules are duplicated into every `AGENTS.md`. Keep the copies identical to `departments/GLOBAL-OPERATING-RULES.md` when you change them, and check that all 38 match.
- Role `SKILL.md` files keep YAML frontmatter with `name`, `slug` and `description`. Save them as UTF-8 without a byte-order mark.

## Verification before reporting work done

- Run `python -m unittest tests.test_deployment_preflight` after changing the deployer.
- Run `python scripts/deploy-paperclip-departments.py --provider <provider> --model <model-id> --phase all --dry-run --state-file <temp path>` and confirm 38 agents with unique slugs.
- Run `python -m unittest tests.test_launcher_bridge` after changing `scripts/launcher_bridge.py`. Never run the bridge with `--apply` without explicit user instruction.
- Report exactly which checks ran and which were not run. Do not present offline results as live deployment results.
