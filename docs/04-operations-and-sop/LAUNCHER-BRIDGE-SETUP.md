# Launcher bridge: setup

The bridge moves `ai:<role>` tasks from the MediaBubble Launcher to Paperclip and posts drafts back. Design: [LAUNCHER-PAPERCLIP-BRIDGE-DESIGN.md](../03-architecture-and-stack/LAUNCHER-PAPERCLIP-BRIDGE-DESIGN.md).

Every step that touches the live Launcher or runs with `--apply` needs the owner's approval.

## 1. Before you start

- The Launcher change is deployed (branch `feat/paperclip-bridge` in `mediabubble-adv/mediaBubble`).
- Paperclip is running on this machine with the pilot agents deployed.

## 2. Create the bridge key

In the Launcher repository, with the database environment loaded:

```powershell
node apps/launcher/scripts/create-bridge-key.mjs
```

The key is printed once. Save it in the secrets manager. It expires after 90 days. To cancel it:

```powershell
node apps/launcher/scripts/create-bridge-key.mjs --revoke
```

## 3. Configure

Copy `scripts/launcher-bridge.example.json` to `scripts/launcher-bridge.json` (git ignores it) and fill in:

| Key | Value |
|---|---|
| `enabled` | `true` to run; `false` stops all changes |
| `launcherUrl` | The Launcher address (https) |
| `paperclipUrl` | Paperclip on this machine |
| `companyId` | Paperclip company id |
| `clients` | Launcher client ID to a distinct Paperclip project ID. Unlisted clients are skipped |
| `roles` | Role slug (as used in the `ai:` tag) to the id of its Paperclip agent. The deploy receipt lists each agent's slug and id |
| `maxNewTasksPerDay` | Nonnegative count of new issue attempts per Africa/Cairo calendar day. Zero pauses new issues. Manage spending separately |

Python needs IANA time zone data for `Africa/Cairo`. Verify it with `python -c "from zoneinfo import ZoneInfo; print(ZoneInfo('Africa/Cairo'))"`. If unavailable, provision the time zone data in the approved runtime before scheduling.

Provide `LAUNCHER_BRIDGE_KEY`, and `PAPERCLIP_API_KEY` if your Paperclip needs one, from the secrets manager. Do not write them into files.

## 4. Dry run

```powershell
python scripts/launcher_bridge.py --config scripts/launcher-bridge.json
```

It reads both systems and prints what it would do. It changes nothing.

## 5. Schedule

After the dry run looks right, run with `--apply` every five minutes in Windows Task Scheduler. With the 1Password CLI, the action is:

```text
Program:   op
Arguments: run --env-file=<file of op:// references> -- python scripts/launcher_bridge.py --config scripts/launcher-bridge.json --apply
Start in:  <this repository>
```

State and lock files are kept beside the config. Preserve state when investigating damage or an interrupted issue creation. Verify the issue marker, project and assigned agent against the task before resuming. The bridge holds an unconfirmed create for reconciliation and stops new pickup if the project issue listing reaches 500 results. Multiple candidate issues require a human decision.

New issues also carry a `launcher-attempt:<id>` line. Match it to the saved attempt ID to distinguish an interrupted create from an earlier run for the same task.

## 6. Acceptance checks

Use a test client and harmless text.

- [ ] A tagged task reaches **Review** with a draft, and one revision round works.
- [ ] With the bridge key, marking Done, editing, deleting and reading untagged tasks are all refused.
- [ ] A Contributor cannot mark an `ai:*` task Done or remove its tag.
- [ ] A single matching issue is recovered in a disposable test setup. An ambiguous lookup or unconfirmed create is held for reconciliation.
- [ ] Two clients' test tasks land in their own projects.
- [ ] Setting `enabled` to `false` stops all changes.

## Stopping and restarting a task

Moving a task back to **Backlog**, or changing its client, stops the AI work. To restart a stopped or failed task, remove the `ai:` tag (Manager or Admin), wait for one run, then add it again.

## Tests

```powershell
python -m unittest tests.test_launcher_bridge
```
