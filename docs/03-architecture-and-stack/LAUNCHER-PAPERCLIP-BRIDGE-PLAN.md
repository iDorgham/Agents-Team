# Launcher to Paperclip Bridge Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A tagged Launcher task gets an agent draft posted back for human review, without the bridge ever being able to approve or delete work.

**Architecture:** The Launcher gains three key-authenticated `/api/bridge` routes and a Manager-only rule for finishing AI tasks. A standard-library Python script beside Paperclip pulls from those routes, drives Paperclip's issue API and posts drafts back.

**Tech Stack:** Next.js route handlers, Prisma, zod, Jest (Launcher); Python 3.10+ standard library, `unittest` (bridge).

**Spec:** [LAUNCHER-PAPERCLIP-BRIDGE-DESIGN.md](LAUNCHER-PAPERCLIP-BRIDGE-DESIGN.md)

## Global Constraints

- Tasks 1 to 3 are in `mediabubble-adv/mediaBubble`, on a new branch from `master`. Tasks 4 to 7 are in `Bots-paperclip`, on a new branch.
- No push, merge, deploy, live `--apply` run or production database change without the owner's approval.
- AI tag: `ai:<role-slug>`. Statuses: `Backlog`, `In Progress`, `Review`, `Done`. The bridge never sets `Done`.
- Finishing an `ai:*` task, or removing its tag, needs `Manager` or `Admin`.
- Comment limit: 10,000 characters as JavaScript counts them (UTF-16 units).
- At most two revision rounds (three drafts).
- Sent to Paperclip: task title, description and comments only.
- Keys come from `LAUNCHER_BRIDGE_KEY` and `PAPERCLIP_API_KEY`. Never write them, or task text, to logs or files.
- No new dependencies.

## Review Focus

1. Paperclip finishes with no agent comment: the person sees "no draft produced", not an empty comment (Task 6).
2. A long Arabic or emoji draft: every part is under the limit and nothing is cut mid-character (Task 5).
3. Two scheduled runs overlap: the second exits without doing anything (Task 7).
4. A task with two `ai:` tags, an unknown role or an unlisted client: skipped and logged, never guessed (Task 5).
5. A damaged state file: the run stops with an error instead of starting over (Task 7).

---

### Task 1: Bridge key and proxy exemption (Launcher)

**Files:**
- Create: `apps/launcher/lib/bridge/auth.ts`, `apps/launcher/lib/bridge/auth.test.ts`, `apps/launcher/scripts/create-bridge-key.mjs`
- Modify: `apps/launcher/proxy.ts`

**Interfaces:**
- Produces: `hashKey(raw: string): string` (SHA-256 hex); `authenticateBridge(req: Request, db: Pick<PrismaClient, 'api_keys'>, now?: Date): Promise<{ userId: string } | null>`

- [ ] **Step 1: Write failing tests** with a fake `db.api_keys`. `authenticateBridge` returns `{ userId }` for `Authorization: Bearer <raw>` whose hash matches a row with `permissions: ['bridge']`, and updates `last_used_at`. It returns `null` for: no header, unknown key, `revoked_at` set, `expires_at` in the past or missing, and permissions without `'bridge'`.
- [ ] **Step 2: Run** `pnpm run test:launcher`. Expected: FAIL, module not found.
- [ ] **Step 3: Implement** both functions.
- [ ] **Step 4: Exempt the routes in `proxy.ts`.** Before the session check, `if (pathname.startsWith('/api/bridge/')) return cspMiddleware(request)`. Without this the proxy redirects the bridge to `/login`.
- [ ] **Step 5: Write `create-bridge-key.mjs`.** Upsert user `ai-bridge@mediabubble.invalid`, name `AI bridge`, role `Contributor`, no password. Insert an `api_keys` row (name `paperclip-bridge`, permissions `['bridge']`, expiry 90 days) from `randomBytes(32)`. Print the raw key once. `--revoke` sets `revoked_at` on all rows of that user.
- [ ] **Step 6: Run** `pnpm run test:launcher`. Expected: PASS.
- [ ] **Step 7: Commit** `feat(launcher): add bridge API key`.

### Task 2: Bridge routes (Launcher)

**Files:**
- Create: `apps/launcher/lib/bridge/tasks.ts`, `apps/launcher/lib/bridge/tasks.test.ts`, `apps/launcher/app/api/bridge/tasks/route.ts`, `apps/launcher/app/api/bridge/tasks/[id]/comments/route.ts`, `apps/launcher/app/api/bridge/tasks/[id]/status/route.ts`

**Interfaces:**
- Consumes: `authenticateBridge`
- Produces: `isAiTask(tags: string[]): boolean`; `bridgeStatusSchema` = `z.object({ status: z.enum(['In Progress','Review','Backlog']) })`
- `GET /api/bridge/tasks` returns the usual envelope with `data: [{ id, title, description, tags, status, client_id, comments: [{ id, content, created_at, is_bridge }] }]`
- `POST .../comments` takes `{ content }` (`taskCommentSchema`, content only); `PATCH .../status` takes `{ status }`

- [ ] **Step 1: Write failing tests** for `isAiTask` (`['ai:x']` true; `['ai']`, `['AIR']`, `[]` false), the schema (rejects `Done`), and the three handlers with mocked auth and Prisma: 401 without a key; 404 for a missing, deleted, subtask or non-AI task; the list excludes `Done` and non-AI tasks and omits every field not named above; `is_bridge` is true only for the bridge user's comments.
- [ ] **Step 2: Run** `pnpm run test:launcher`. Expected: FAIL.
- [ ] **Step 3: Implement.** Reuse `toResponse`, `readJson`, `ok`, `fail`, `validationError`. The status route also applies `statusSideEffects`, `recordTaskActivity` (actor = bridge user) and `notifyTaskActivityWatchers`, so reviewers are told.
- [ ] **Step 4: Run** `pnpm run test:launcher`. Expected: PASS.
- [ ] **Step 5: Commit** `feat(launcher): add bridge task routes`.

### Task 3: Approval rule (Launcher)

**Files:**
- Create: `apps/launcher/lib/bridge/approval.ts`, `apps/launcher/lib/bridge/approval.test.ts`
- Modify: `apps/launcher/app/api/tasks/[id]/status/route.ts`, `apps/launcher/app/api/tasks/[id]/route.ts` (PUT)

**Interfaces:**
- Produces: `aiTaskViolation(role: Role, existing: { tags: string[]; status: string | null }, next: { status?: string; tags?: string[] }): string | null`

- [ ] **Step 1: Write failing tests.** For an `ai:*` task, a `Contributor` gets a message for `{ status: 'Done' }` and for `tags` with the AI tag removed or changed; `null` for `{ status: 'Review' }` and for adding an ordinary tag. `Manager` and `Admin` always get `null`. A non-AI task always gets `null`.
- [ ] **Step 2: Run** `pnpm run test:launcher`. Expected: FAIL.
- [ ] **Step 3: Implement** with `hasAtLeast(role, 'Manager')`, and in both routes return `fail('forbidden', message, 403)` before any write.
- [ ] **Step 4: Run** `pnpm run test:launcher` and `pnpm run typecheck`. Expected: PASS.
- [ ] **Step 5: Commit** `feat(launcher): require a manager to finish AI tasks`.

### Task 4: Config and HTTP clients (bridge)

**Files:**
- Create: `scripts/launcher_bridge.py`, `scripts/launcher-bridge.example.json`, `tests/test_launcher_bridge.py`
- Modify: `.gitignore` (add `launcher-bridge.json`, `launcher-bridge.state.json`, `launcher-bridge.lock`)

**Interfaces:**
- `load_config(path) -> dict` with keys `enabled`, `launcherUrl`, `paperclipUrl`, `companyId`, `clients`, `roles`, `maxNewTasksPerDay`
- `class BridgeError(Exception)`; `request_json(base, token, method, path, body=None) -> object`
- `class Launcher`: `tasks() -> list`, `comment(task_id, content)`, `set_status(task_id, status)`
- `class Paperclip`: `agents()`, `issues(project_id)`, `get(issue_id)`, `comments(issue_id)` (sorted by `createdAt`), `create(body) -> dict`, `add_comment(issue_id, body, request_id) -> dict` (sends `reopen: true` and `clientRequestId`), `cancel(issue_id)` (`PATCH /api/issues/{id}` with `status: cancelled`)

- [ ] **Step 1: Check formats offline** against the installed packages under `$(npm root -g)/paperclipai/node_modules/@paperclipai`: `createIssueSchema`, `addIssueCommentSchema`, `updateIssueSchema` in `shared/dist/validators/issue.js`, and the list routes in `server/dist/routes/issues.js`. Record any difference in the design doc.
- [ ] **Step 2: Write failing tests.** `load_config` rejects a missing key, a non-HTTPS `launcherUrl` (localhost excepted) and a `paperclipUrl` that is not loopback. Each client method sends the expected method, path and body (patched `urlopen`). An HTTP error raises `BridgeError` whose text contains neither the token nor the response body.
- [ ] **Step 3: Run** `python -m unittest tests.test_launcher_bridge`. Expected: FAIL.
- [ ] **Step 4: Implement** with `urllib.request`, 30-second timeout.
- [ ] **Step 5: Run** the tests. Expected: PASS.
- [ ] **Step 6: Commit** `feat(bridge): config and API clients`.

### Task 5: Picking up tasks (bridge)

**Files:** Modify `scripts/launcher_bridge.py`, `tests/test_launcher_bridge.py`

**Interfaces:**
- `role_of(task, roles) -> str | None`; `split_draft(text, draft_id, limit=10000) -> list[str]` (each part ends `\n\n[draft <draft_id> <i>/<n>]`)
- `run_once(cfg, state, launcher, paperclip, apply, today, save=lambda state: None) -> list[str]`
- State: `{"tasks": {taskId: {"issueId", "phase": "working"|"submitted"|"blocked"|"stopped", "requestedAt"}}, "created": {date: count}}`

- [ ] **Step 1: Write failing tests** with fake clients:
  - A tagged `Backlog` task creates one issue (`status: "todo"`, mapped `projectId`, `assigneeAgentId` of the agent whose `role` matches, description ending `launcher-task:<id>`), then sets `In Progress`.
  - Two `ai:` tags, unknown role, no matching agent or unlisted client: nothing is created and an action line says why.
  - `maxNewTasksPerDay` reached: nothing more is created that day.
  - With no state entry, a marker issue is adopted instead of creating: `Backlog` adopts only `backlog`, `todo` or `in_progress` issues; `In Progress` adopts any not `cancelled` (none found: leave the task alone); `Review` records `submitted`.
  - `apply=False` makes no write to either client and no `save` call; `enabled: false` makes no calls.
  - `split_draft` on 25,000 Arabic and emoji characters: every part's `len(part.encode("utf-16-le")) // 2 <= 10000`, and the parts without footers join to the original.
- [ ] **Step 2: Run** the tests. Expected: FAIL.
- [ ] **Step 3: Implement.** Call `save(state)` after every write.
- [ ] **Step 4: Run** the tests. Expected: PASS.
- [ ] **Step 5: Commit** `feat(bridge): pick up tagged tasks`.

### Task 6: Drafts, revisions and endings (bridge)

**Files:** Modify `scripts/launcher_bridge.py`, `tests/test_launcher_bridge.py`

**Interfaces:**
- Consumes: `run_once`, `split_draft`
- `draft_ids(task) -> list[str]`: distinct ids from footers of `is_bridge` comments, oldest first

- [ ] **Step 1: Write failing tests:**
  - `working` and issue `done` or `in_review`: posts the newest comment by the assigned agent (only one newer than `requestedAt`, if set), sets `Review`, phase `submitted`.
  - Parts already on the task are not posted again (restart after a partial post).
  - Finished with no agent comment, or issue `blocked` or `cancelled`: one comment beginning `AI could not complete this task:` (`no draft was produced` when empty), task to `Backlog`, issue cancelled if not already, phase `blocked`, no retry.
  - `submitted` and `In Progress`: sends the non-bridge comments newer than the last bridge comment, with `request_id = uuid5(NAMESPACE_URL, taskId + last draft id)`; stores the returned `createdAt` as `requestedAt`; phase `working`. With no new comment, does nothing.
  - Three drafts already posted and another change asked: one comment `Two revision rounds used. A person needs to take over.`, phase `stopped`.
  - A task in state but absent from the list: cancel its issue if `working`, then drop the entry.
- [ ] **Step 2: Run** the tests. Expected: FAIL.
- [ ] **Step 3: Implement** inside `run_once`. One task's `BridgeError` is logged and the others still run.
- [ ] **Step 4: Run** the tests. Expected: PASS.
- [ ] **Step 5: Commit** `feat(bridge): post drafts and handle revisions`.

### Task 7: Command line, state, lock and setup guide (bridge)

**Files:**
- Modify: `scripts/launcher_bridge.py`, `tests/test_launcher_bridge.py`, `README.md`, `AGENTS.md`
- Create: `docs/04-operations-and-sop/LAUNCHER-BRIDGE-SETUP.md`

**Interfaces:**
- `main(argv=None) -> int`: `--config` (required), `--apply`
- `load_state(path)`, `save_state(path, state)` (temporary file then `os.replace`); state and lock sit beside the config

- [ ] **Step 1: Write failing tests.** Missing state file gives empty state; invalid JSON returns exit code 2 and leaves the file unchanged. An existing lock file newer than 15 minutes returns 0 with no calls; an older one is taken over; the lock is removed after errors too. No `--apply` writes no state.
- [ ] **Step 2: Run** the tests. Expected: FAIL.
- [ ] **Step 3: Implement**, creating the lock with `open(path, "x")`.
- [ ] **Step 4: Write the setup guide:** create and revoke the key, load both keys from the secrets manager, dry run, the five-minute Task Scheduler entry, the off switch, and the acceptance checks listed under "Done when" in the design. Add the test command to `AGENTS.md` and link the guide from `README.md`.
- [ ] **Step 5: Run** `python -m unittest tests.test_launcher_bridge tests.test_deployment_preflight`. Expected: PASS.
- [ ] **Step 6: Commit** `feat(bridge): command line and setup guide`.

---

## After the code

Each needs the owner's approval: deploy the Launcher change, create the key in production, run the bridge without `--apply`, then with it on one test client.
