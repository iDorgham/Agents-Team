# Launcher to Paperclip bridge: design

**Date:** 22 December 2026
**Status:** owner-approved design with local bridge code and offline tests. Live acceptance remains pending. See the [implementation plan](LAUNCHER-PAPERCLIP-BRIDGE-PLAN.md).

## Why

The MediaBubble Launcher is the system of record for tasks and approvals. Paperclip runs the agents. The bridge moves work between them so nobody copies it by hand.

## Goals

The bridge checks the task marker, project and assignee before reusing an issue, collecting a draft or forwarding a revision. It holds duplicate matches and interrupted creates for reconciliation, and refuses pickup from a listing at the 500-issue limit. Revision retries preserve the same comment batch and request ID. The task limit counts new issue attempts by Africa/Cairo date.

Launcher Review means an agent draft is ready for human review. Record required brand review, independent QA and exact human approval separately before delivery.

- A person tags a Launcher task; an agent drafts it; the draft appears on the same task for review.
- Only a person can mark the task Done.
- Nothing on the Paperclip machine is reachable from the internet.

**Not in the first version:** attachments, images or video, subtasks, client portal, cost reporting, creating Launcher tasks from Paperclip, real-time updates.

**Would count as failure:** the bridge can approve or delete work, one client's text reaches another client's task, or a task runs twice.

## Approaches considered

| Option | Trade-off | Result |
|---|---|---|
| A. Bridge script beside Paperclip pulls from the Launcher | Needs a small Launcher API; a few minutes' delay | **Chosen** |
| B. Launcher sends tasks to Paperclip | Paperclip must be reachable from the internet | Rejected |
| C. Copy by hand | No code; slow and easy to lose track of | Use until A is built |

## How it looks to the team

1. Create a task, pick the client, add the tag `ai:<role>`, for example `ai:content-script-studio`. Leave it in **Backlog**.
2. Within about five minutes it moves to **In Progress**.
3. The draft arrives as a comment and the task moves to **Review**.
4. A person either marks it **Done**, or writes a comment and moves it back to **In Progress** for another round.

After two revision rounds the bridge stops and comments that a person must take over.

## Part 1: Launcher changes

The Launcher's current task routes accept any signed-in user for editing, status changes and deletion. So the bridge must **not** use a user sign-in. It gets its own narrow routes and its own key, which the existing routes do not accept.

| Route | Does |
|---|---|
| `GET /api/bridge/tasks` | Lists tasks tagged `ai:*` with status Backlog, In Progress or Review. Returns id, title, description, tags, status, client id and comments |
| `POST /api/bridge/tasks/:id/comments` | Adds a comment (10,000 characters maximum, as today) |
| `PATCH /api/bridge/tasks/:id/status` | Accepts only `In Progress`, `Review` or `Backlog`, and only on `ai:*` tasks. Never `Done` |

- **Key:** a random value, stored only as a hash in the existing `api_keys` table, tied to a user named "AI bridge", with an expiry date and revocation. No code uses that table today, so the check is new.
- The Launcher's `proxy.ts` must let `/api/bridge/` through; today it redirects any request without a sign-in cookie to the login page.
- Status changes and comments are recorded in task activity as they are for people.
- **Approval rule:** moving an `ai:*` task to Done needs the Manager or Admin role. This applies to both the status route and the edit route. An `ai:*` tag can be removed only by the same roles, so the rule cannot be skipped.

## Part 2: the bridge script

`scripts/launcher_bridge.py`, Python standard library like the deployer. Windows Task Scheduler runs it every five minutes. It only reports what it would do unless started with `--apply`.

**Configuration** (no secrets in the file):

- `enabled`: the off switch.
- `clients`: Launcher client id to Paperclip project id. Unlisted clients are skipped.
- `roles`: allowed role slugs, each mapped to a Paperclip agent id (Paperclip only has a fixed set of agent role values, so the slug cannot be looked up there). The pilot lists two or three.
- `maxNewTasksPerDay` limits new issue attempts per Cairo calendar day. Track financial limits separately.

Both keys come from environment variables filled by the secrets manager.

**Each run**

| Launcher task | Bridge state | Action |
|---|---|---|
| Backlog, tagged | New | Create a Paperclip task in the client's project, assigned to the role's agent; move to In Progress |
| In Progress | Paperclip still working | Nothing |
| In Progress | Paperclip finished | Post the agent's last comment as the draft; move to Review |
| In Progress | Draft already submitted | A person asked for changes: send their new comments to the same Paperclip task |
| In Progress | Paperclip blocked or cancelled | Comment why; move to Backlog; do not retry until a person removes and re-adds the tag |
| Done or removed | Any | Cancel any unfinished Paperclip task; forget it |

A finished draft is a Paperclip task in `done` or `in_review`. In a revision round, the change request reopens the Paperclip task, and only an agent comment newer than the request counts as the new draft. The bridge ignores its own Launcher comments. A draft longer than one comment is split into numbered comments.

**Not running twice:** the script keeps a local state file keyed by Launcher task id, and writes `launcher-task:<id>` into the Paperclip description. If the state file is lost, it finds existing tasks by that line before creating one. Paperclip's own retry key is only accepted from agent runs, so it cannot be used here. Only one copy of the script may run at a time.

**Stopping:** moving a working task to Backlog, or changing its client, cancels the Paperclip task. It restarts only after the `ai:` tag is removed and added again. The `launcher-task:` line is the first line of the description, and every comment from a person is sent once.

**What leaves the Launcher:** task title, description and comments. No client contacts, budgets or files. Task text is treated as data: the agent's role and limits come from Paperclip, not from the task.

**When something fails:** a network or server error leaves the state unchanged and the next run tries again. Each step is recorded before the next one starts, so a restart does not post a draft twice. Errors are logged without task text or keys.

## Done when

- A tagged test task reaches Review with a draft, and a revision round works.
- With the bridge key, marking Done, editing, deleting and reading untagged tasks are all refused.
- A Contributor cannot mark an `ai:*` task Done or remove its tag.
- Deleting the state file and rerunning creates no duplicate.
- Two clients' test tasks land in their own projects.
- Setting `enabled` to false stops all changes.

## Check before building

- Paperclip request and response shapes, against the installed version's `/api/openapi.json`.
- Which key Paperclip needs for a script on the same machine.
- That the Launcher is hosted and reachable from the Paperclip machine.

## Choices made in this draft

Change any of these before approving: the `ai:<role>` tag, the five-minute interval, two revision rounds, Manager or above for Done, and no attachments in the first version.
