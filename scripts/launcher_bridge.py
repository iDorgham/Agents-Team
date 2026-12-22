#!/usr/bin/env python3
"""Bridge MediaBubble Launcher tasks to Paperclip agents and post drafts back.

Design: docs/03-architecture-and-stack/LAUNCHER-PAPERCLIP-BRIDGE-DESIGN.md
"""
from __future__ import annotations

import argparse
import copy
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

LOOPBACK_HOSTS = {"localhost", "127.0.0.1", "::1"}
CONFIG_KEYS = ("enabled", "launcherUrl", "paperclipUrl", "companyId", "clients", "roles", "maxNewTasksPerDay")


MARKER = "launcher-task:"
ATTEMPT_MARKER = "launcher-attempt:"
DRAFT_FOOTER = re.compile(r"\[draft (\S+) \d+/\d+\]\s*$")
MAX_DRAFTS = 3
ISSUE_LOOKUP_LIMIT = 500
STALE_LOCK_SECONDS = 15 * 60


class BridgeError(Exception):
    """An error whose message is safe to log: no keys and no task text."""


def load_config(path: Path) -> dict:
    try:
        config = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise BridgeError(f"cannot read config: {type(error).__name__}") from None
    if not isinstance(config, dict):
        raise BridgeError("bridge config must be a JSON object")
    missing = [key for key in CONFIG_KEYS if key not in config]
    if missing:
        raise BridgeError(f"config is missing: {', '.join(missing)}")
    if type(config["enabled"]) is not bool or type(config["maxNewTasksPerDay"]) is not int:
        raise BridgeError("enabled must be boolean and maxNewTasksPerDay must be an integer")
    if config["maxNewTasksPerDay"] < 0:
        raise BridgeError("maxNewTasksPerDay must be nonnegative")
    for key in ("clients", "roles"):
        mapping = config[key]
        if not isinstance(mapping, dict) or not all(
            valid_id(source) and valid_id(target) for source, target in mapping.items()
        ):
            raise BridgeError(f"{key} must map nonempty IDs to nonempty IDs")
    if len(set(config["clients"].values())) != len(config["clients"]):
        raise BridgeError("each Launcher client requires its own Paperclip project")
    if not valid_id(config["companyId"]):
        raise BridgeError("companyId must be a nonempty ID")
    for key in ("launcherUrl", "paperclipUrl"):
        try:
            raw = config[key]
            if not isinstance(raw, str) or any(c.isspace() for c in raw):
                raise ValueError
            url = urllib.parse.urlsplit(raw)
            _ = url.port
            if (url.scheme not in ("http", "https") or not url.hostname or url.username is not None
                    or url.query or url.fragment):
                raise ValueError
        except ValueError:
            raise BridgeError(f"{key} must be an HTTP(S) base URL without credentials, query or fragment") from None
        if url.hostname not in LOOPBACK_HOSTS and (key == "paperclipUrl" or url.scheme != "https"):
            raise BridgeError(f"{key} violates the local/HTTPS connection requirement")
    return config


def valid_id(value: object) -> bool:
    return isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9_-]+", value))


def cairo_day(now: datetime.datetime) -> str:
    try:
        return now.astimezone(ZoneInfo("Africa/Cairo")).date().isoformat()
    except ZoneInfoNotFoundError:
        raise BridgeError("Africa/Cairo time zone data is unavailable") from None


def request_json(base: str, token: str | None, method: str, path: str, body: object = None) -> object:
    headers = {"Accept": "application/json"}
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(base.rstrip("/") + path, data=data, headers=headers, method=method)
    route = path.split("?")[0]
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read()
        return json.loads(raw) if raw else None
    except urllib.error.HTTPError as error:
        raise BridgeError(f"{method} {route} failed with HTTP {error.code}") from None
    except (OSError, ValueError) as error:
        raise BridgeError(f"{method} {route} failed: {type(error).__name__}") from None


class Launcher:
    def __init__(self, base: str, token: str):
        self.base, self.token = base, token

    def _call(self, method: str, path: str, body: object = None) -> object:
        return request_json(self.base, self.token, method, f"/api/bridge/tasks{path}", body)

    def tasks(self) -> list:
        return self._call("GET", "")["data"]

    def comment(self, task_id: str, content: str) -> None:
        self._call("POST", f"/{task_id}/comments", {"content": content})

    def set_status(self, task_id: str, status: str) -> None:
        self._call("PATCH", f"/{task_id}/status", {"status": status})


class Paperclip:
    def __init__(self, base: str, token: str | None, company_id: str):
        self.base, self.token, self.company_id = base, token, company_id

    def _call(self, method: str, path: str, body: object = None):
        return request_json(self.base, self.token, method, path, body)

    def issues(self, project_id: str) -> list:
        query = urllib.parse.urlencode({"projectId": project_id, "limit": ISSUE_LOOKUP_LIMIT})
        return self._call("GET", f"/api/companies/{self.company_id}/issues?{query}")

    def get(self, issue_id: str) -> dict:
        return self._call("GET", f"/api/issues/{issue_id}")

    def comments(self, issue_id: str) -> list:
        return sorted(self._call("GET", f"/api/issues/{issue_id}/comments"), key=lambda c: c["createdAt"])

    def create(self, body: dict) -> dict:
        return self._call("POST", f"/api/companies/{self.company_id}/issues", body)

    def add_comment(self, issue_id: str, body: str, request_id: str) -> dict:
        payload = {"body": body, "reopen": True, "clientRequestId": request_id}
        return self._call("POST", f"/api/issues/{issue_id}/comments", payload)

    def reopen(self, issue_id: str) -> None:
        """A comment alone does not move an in_review task back into work."""
        self._call("PATCH", f"/api/issues/{issue_id}", {"status": "todo"})

    def cancel(self, issue_id: str) -> None:
        self._call("PATCH", f"/api/issues/{issue_id}", {"status": "cancelled"})


def role_of(task: dict, roles: dict) -> str | None:
    tags = [tag[3:] for tag in task.get("tags") or [] if tag.startswith("ai:")]
    return tags[0] if len(tags) == 1 and tags[0] in roles else None


def _units(text: str) -> int:
    """Length as JavaScript counts it, which is what the Launcher limits."""
    return len(text.encode("utf-16-le")) // 2


def split_draft(text: str, draft_id: str, limit: int = 10000) -> list[str]:
    room = limit - _units(f"\n\n[draft {draft_id} 999/999]")
    chunks, current, used = [], [], 0
    for char in text:
        size = _units(char)
        if used + size > room:
            chunks.append("".join(current))
            current, used = [], 0
        current.append(char)
        used += size
    chunks.append("".join(current))
    return [f"{chunk}\n\n[draft {draft_id} {n}/{len(chunks)}]" for n, chunk in enumerate(chunks, 1)]


def _bridge_comments(task: dict) -> list:
    return sorted((c for c in task.get("comments") or [] if c["is_bridge"]), key=lambda c: c["created_at"])


def draft_ids(task: dict) -> list[str]:
    ids: list[str] = []
    for comment in _bridge_comments(task):
        found = DRAFT_FOOTER.search(comment["content"])
        if found and found.group(1) not in ids:
            ids.append(found.group(1))
    return ids


def _person_comments(task: dict) -> list:
    return sorted((c for c in task.get("comments") or [] if not c["is_bridge"]), key=lambda c: c["created_at"])


class _Run:
    """One pass over the Launcher's AI tasks. Every write goes through `do`."""

    def __init__(self, cfg, state, launcher, paperclip, apply, today, save):
        self.cfg, self.launcher, self.paperclip = cfg, launcher, paperclip
        self.apply, self.today, self.save = apply, today, save
        self.state = state if apply else copy.deepcopy(state)
        self.tasks = self.state.setdefault("tasks", {})
        self.state.setdefault("created", {})
        self.actions: list[str] = []

    def log(self, message: str) -> None:
        self.actions.append(message if self.apply else f"would {message}")

    def do(self, message: str, write, *args):
        self.log(message)
        return write(*args) if self.apply else {}

    def remember(self, task_id: str, **fields) -> None:
        self.tasks.setdefault(task_id, {}).update(fields)
        self.persist()

    def persist(self) -> None:
        if self.apply:
            self.save(self.state)

    def status(self, task_id: str, status: str) -> None:
        self.do(f"move {task_id} to {status}", self.launcher.set_status, task_id, status)

    def say(self, task_id: str, content: str) -> None:
        self.do(f"comment on {task_id}", self.launcher.comment, task_id, content)

    def notice(self, task: dict, content: str) -> None:
        """Say something once, even if a later step fails and the run repeats."""
        if not any(c["content"].strip() == content for c in _bridge_comments(task)):
            self.say(task["id"], content)

    def cancel(self, issue_id: str) -> None:
        self.do(f"cancel {issue_id}", self.paperclip.cancel, issue_id)

    def claim(self, task_id: str) -> None:
        self.status(task_id, "In Progress")
        self.remember(task_id, claimed=True)

    def handle(self, task: dict) -> None:
        task_id, status = task["id"], task["status"]
        entry = self.tasks.get(task_id)
        if entry is None or entry["phase"] == "creating":
            self.pick_up(task, entry)
        elif entry["phase"] not in ("working", "submitted"):
            return
        elif self.cfg["clients"].get(task.get("client_id")) != entry["projectId"]:
            # The old client's Paperclip task must never receive the new client's text.
            self.stop(task, entry, "AI work stopped because the client changed. "
                                   "Remove the ai: tag and add it again to restart.")
        elif not self.current_assignment(task, entry):
            self.identity_failure(task_id)
        elif entry["phase"] == "submitted":
            if status == "In Progress":
                self.revise(task, entry)
        elif status == "Backlog":
            if entry.get("claimed"):
                self.stop(task, entry, "AI work stopped because the task was moved to Backlog. "
                                       "Remove the ai: tag and add it again to restart.")
            elif self.verified_issue(task_id, entry, self.current_assignment(task, entry)):
                self.claim(task_id)
            else:
                self.identity_failure(task_id)
        elif status == "In Progress":
            if not entry.get("claimed"):
                self.remember(task_id, claimed=True)
            self.collect(task, entry)

    def current_assignment(self, task: dict, entry: dict) -> str | None:
        role = role_of(task, self.cfg["roles"])
        agent = self.cfg["roles"].get(role)
        if agent and entry.get("role", role) == role and entry.get("agentId", agent) == agent:
            return agent
        return None

    def verified_issue(self, task_id: str, entry: dict, agent: str | None) -> dict | None:
        issue_id = entry["issueId"]
        if not valid_id(issue_id):
            return None
        issue = self.paperclip.get(issue_id)
        if (isinstance(issue, dict) and agent and issue.get("id") == issue_id and issue.get("projectId") == entry["projectId"]
                and issue.get("assigneeAgentId") == agent
                and self.has_markers(issue, task_id, entry.get("attemptId"))):
            return issue
        return None

    @staticmethod
    def has_markers(issue: dict, task_id: str, attempt: str | None) -> bool:
        lines = (issue.get("description") or "").splitlines()
        return MARKER + task_id in lines and (attempt is None or ATTEMPT_MARKER + attempt in lines)

    def identity_failure(self, task_id: str) -> None:
        self.actions.append(f"error on {task_id}: issue or assignment identity changed; reconcile manually")
        self.remember(task_id, phase="stopped")

    def stop(self, task: dict, entry: dict, reason: str) -> None:
        if entry["phase"] == "working":
            agent = entry.get("agentId") or self.current_assignment(task, entry)
            if not self.verified_issue(task["id"], entry, agent):
                self.identity_failure(task["id"])
                return
            self.cancel(entry["issueId"])
        self.notice(task, reason)
        if task["status"] == "In Progress":
            self.status(task["id"], "Backlog")
        self.remember(task["id"], phase="stopped")

    def pick_up(self, task: dict, pending: dict | None) -> None:
        task_id, status = task["id"], task["status"]
        role = role_of(task, self.cfg["roles"])
        project = self.cfg["clients"].get(task.get("client_id"))
        if role is None or project is None:
            reason = "needs exactly one allowed ai: tag" if role is None else "client is not listed"
            self.actions.append(f"skipped {task_id}: {reason}")
            return
        agent = self.cfg["roles"][role]
        if pending and (pending["projectId"] != project or not self.current_assignment(task, pending)):
            self.identity_failure(task_id)
            return
        inventory = self.paperclip.issues(project)
        if len(inventory) >= ISSUE_LOOKUP_LIMIT:
            raise BridgeError("issue lookup reached its limit; reconcile manually")
        attempt = pending.get("attemptId") if pending else None
        matches = [i for i in inventory
                   if self.has_markers(i, task_id, attempt) and i["status"] != "cancelled"]
        # A fresh Backlog task must not inherit an old finished answer. After an
        # interrupted create, even a finished task is the one we just made.
        if status == "Backlog" and pending is None:
            matches = [i for i in matches if i["status"] in ("backlog", "todo", "in_progress")]
        if len(matches) > 1:
            raise BridgeError("multiple issues share the task marker; reconcile manually")
        if matches:
            candidate = {"issueId": matches[0].get("id"), "projectId": project, "attemptId": attempt}
            if not self.verified_issue(task_id, candidate, agent):
                raise BridgeError("issue identity could not be verified; reconcile manually")
            self.log(f"adopt {matches[0]['id']} for {task_id}")
            posted = _bridge_comments(task)
            last = posted[-1]["created_at"] if posted else None
            sent = (pending or {}).get("sent")
            if sent is None:
                sent = [c["id"] for c in _person_comments(task) if last is None or c["created_at"] <= last]
            self.remember(task_id, issueId=matches[0]["id"], projectId=project, requestedAt=None, sent=sent,
                          role=role, agentId=agent,
                          phase="submitted" if status == "Review" else "working", claimed=status != "Backlog")
            if status == "Backlog":
                self.claim(task_id)
        elif pending is not None:
            raise BridgeError("previous issue creation is unconfirmed; reconcile manually")
        elif status == "Backlog":
            self.create(task, role, project)

    def create(self, task: dict, role: str, project: str) -> None:
        task_id = task["id"]
        count = self.state["created"].get(self.today, 0)
        if count >= self.cfg["maxNewTasksPerDay"]:
            self.actions.append(f"skipped {task_id}: daily limit reached")
            return
        comments = _person_comments(task)
        # The marker goes first: Paperclip cuts long descriptions in its issue list.
        attempt = uuid.uuid4().hex
        parts = [MARKER + task_id, ATTEMPT_MARKER + attempt, task.get("description") or ""]
        if comments:
            parts.append("Comments on the task:\n\n" + "\n\n".join(c["content"] for c in comments))
        body = {
            "title": task["title"],
            "description": "\n\n".join(parts),
            "status": "todo",
            "projectId": project,
            "assigneeAgentId": self.cfg["roles"][role],
        }
        # Recorded before the request, so a lost reply cannot cause a second task.
        self.state["created"] = {self.today: count + 1}
        self.remember(task_id, issueId="", projectId=project, phase="creating", role=role, attemptId=attempt,
                      agentId=self.cfg["roles"][role], sent=[c["id"] for c in comments])
        issue = self.do(f"create a Paperclip task for {task_id}", self.paperclip.create, body)
        if self.apply and (not isinstance(issue, dict) or not valid_id(issue.get("id"))):
            raise BridgeError("create response did not identify an issue; reconcile manually")
        self.remember(task_id, issueId=issue.get("id", ""), phase="working", requestedAt=None,
                      claimed=False, sent=[c["id"] for c in comments])
        self.claim(task_id)

    def collect(self, task: dict, entry: dict) -> None:
        task_id, issue_id = task["id"], entry["issueId"]
        issue = self.verified_issue(task_id, entry, self.current_assignment(task, entry))
        if issue is None:
            self.identity_failure(task_id)
            return
        if issue["status"] in ("blocked", "cancelled"):
            self.fail(task, issue, f"the Paperclip task is {issue['status']}")
            return
        if issue["status"] not in ("done", "in_review"):
            return
        since = entry.get("requestedAt")
        drafts = [c for c in self.paperclip.comments(issue_id)
                  if c.get("authorAgentId") == issue.get("assigneeAgentId") and c.get("body", "").strip()
                  and (not since or c["createdAt"] > since)]
        if not drafts:
            self.fail(task, issue, "no draft was produced")
            return
        draft = drafts[-1]
        posted = [c["content"].rstrip() for c in _bridge_comments(task)]
        for part in split_draft(draft["body"].strip(), draft["id"]):
            footer = part[part.rindex("[draft "):]
            if not any(content.endswith(footer) for content in posted):
                self.say(task_id, part)
        self.status(task_id, "Review")
        self.remember(task_id, phase="submitted")

    def fail(self, task: dict, issue: dict, reason: str) -> None:
        self.notice(task, f"AI could not complete this task: {reason}.")
        self.status(task["id"], "Backlog")
        self.remember(task["id"], phase="blocked")
        if issue["status"] != "cancelled":
            self.cancel(issue["id"])

    def revise(self, task: dict, entry: dict) -> None:
        task_id = task["id"]
        sent = entry.get("sent") or []
        requests = [c for c in _person_comments(task) if c["id"] not in sent]
        queued = entry.get("revisionIds")
        if queued is not None:
            by_id = {c["id"]: c for c in requests}
            if any(cid not in by_id for cid in queued):
                raise BridgeError("pending revision lost a source comment; reconcile manually")
            requests = [by_id[cid] for cid in queued]
        if not requests:
            return
        if not self.verified_issue(task_id, entry, self.current_assignment(task, entry)):
            self.identity_failure(task_id)
            return
        if len(draft_ids(task)) >= MAX_DRAFTS:
            self.notice(task, "Two revision rounds used. A person needs to take over.")
            self.remember(task_id, phase="stopped")
            return
        ids = [c["id"] for c in requests]
        if entry.get("attemptId"):
            request_key = json.dumps([task_id, entry["issueId"], ids])
        else:
            # Preserve the request ID for work already in flight before attempt markers.
            request_key = task_id + ",".join(ids)
        request_id = str(uuid.uuid5(uuid.NAMESPACE_URL, request_key))
        self.remember(task_id, revisionIds=ids)
        body = "Changes requested:\n\n" + "\n\n".join(c["content"] for c in requests)
        self.do(f"reopen {entry['issueId']}", self.paperclip.reopen, entry["issueId"])
        reply = self.do(f"send changes for {task_id}", self.paperclip.add_comment, entry["issueId"], body, request_id)
        if self.apply and (not isinstance(reply, dict) or not reply.get("createdAt")):
            raise BridgeError("revision response did not confirm a timestamp; reconcile manually")
        self.remember(task_id, phase="working", requestedAt=reply.get("createdAt"), sent=sent + ids,
                      revisionIds=None)

    def forget(self, listed: set) -> None:
        for task_id in [t for t in self.tasks if t not in listed]:
            entry = self.tasks[task_id]
            if entry["phase"] == "creating":
                continue
            if entry["phase"] == "working":
                agent = entry.get("agentId") or self.paperclip.get(entry["issueId"]).get("assigneeAgentId")
                if agent not in self.cfg["roles"].values() or not self.verified_issue(task_id, entry, agent):
                    self.identity_failure(task_id)
                    continue
                self.cancel(entry["issueId"])
            del self.tasks[task_id]
            self.persist()


def run_once(cfg, state, launcher, paperclip, apply, today, save=lambda state: None) -> list[str]:
    if not cfg["enabled"]:
        return ["disabled: nothing to do"]
    run = _Run(cfg, state, launcher, paperclip, apply, today, save)
    listed = launcher.tasks()
    for task in listed:
        try:
            run.handle(task)
        except BridgeError as error:
            run.actions.append(f"error on {task['id']}: {error}")
    try:
        run.forget({task["id"] for task in listed})
    except BridgeError as error:
        run.actions.append(f"error while cleaning up: {error}")
    return run.actions


def load_state(path: Path) -> dict:
    """A missing file means a first run. A damaged one stops the run."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except (OSError, ValueError) as error:
        raise BridgeError(f"cannot read state file {path}: {type(error).__name__}") from None


def save_state(path: Path, state: dict) -> None:
    temporary = Path(f"{path}.tmp")
    temporary.write_text(json.dumps(state, indent=2), encoding="utf-8")
    os.replace(temporary, path)


def _acquire(lock: Path) -> bool:
    if lock.exists() and time.time() - lock.stat().st_mtime > STALE_LOCK_SECONDS:
        lock.unlink(missing_ok=True)
    try:
        open(lock, "x").close()
    except FileExistsError:
        return False
    return True


def main(argv: list | None = None) -> int:
    parser = argparse.ArgumentParser(description="Move AI tasks between the Launcher and Paperclip.")
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--apply", action="store_true", help="make changes; without it, only report them")
    args = parser.parse_args(argv)
    state_path = args.config.parent / "launcher-bridge.state.json"
    lock = args.config.parent / "launcher-bridge.lock"
    try:
        config = load_config(args.config)
        if not config["enabled"]:
            print("disabled: nothing to do")
            return 0
        key = os.environ.get("LAUNCHER_BRIDGE_KEY")
        if not key:
            raise BridgeError("LAUNCHER_BRIDGE_KEY is not set")
        if not _acquire(lock):
            print("another run is in progress")
            return 0
        try:
            actions = run_once(
                config,
                load_state(state_path),
                Launcher(config["launcherUrl"], key),
                Paperclip(config["paperclipUrl"], os.environ.get("PAPERCLIP_API_KEY"), config["companyId"]),
                args.apply,
                cairo_day(datetime.datetime.now(datetime.timezone.utc)),
                lambda state: save_state(state_path, state),
            )
        finally:
            lock.unlink(missing_ok=True)
    except BridgeError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print("\n".join(actions) or "nothing to do")
    return 1 if any(action.startswith("error") for action in actions) else 0


if __name__ == "__main__":
    raise SystemExit(main())
