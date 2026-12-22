from __future__ import annotations

import importlib.util
import io
import json
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("launcher_bridge", ROOT / "scripts" / "launcher_bridge.py")
assert SPEC and SPEC.loader
bridge = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bridge)

GOOD_CONFIG = {
    "enabled": True,
    "launcherUrl": "https://launcher.example.com",
    "paperclipUrl": "http://127.0.0.1:3100",
    "companyId": "co-1",
    "clients": {"client-1": "project-1"},
    "roles": {"writer": "agent-1"},
    "maxNewTasksPerDay": 5,
}


def write_json(directory: str, name: str, value: object) -> Path:
    path = Path(directory) / name
    path.write_text(json.dumps(value), encoding="utf-8")
    return path


class FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class ConfigTests(unittest.TestCase):
    def load(self, **overrides):
        with tempfile.TemporaryDirectory() as tmp:
            config = {**GOOD_CONFIG, **overrides}
            config = {k: v for k, v in config.items() if v is not None}
            return bridge.load_config(write_json(tmp, "c.json", config))

    def test_good_config_loads(self):
        self.assertEqual(self.load()["companyId"], "co-1")

    def test_missing_key_is_rejected(self):
        with self.assertRaises(bridge.BridgeError):
            self.load(clients=None)

    def test_plain_http_launcher_is_rejected_except_localhost(self):
        with self.assertRaises(bridge.BridgeError):
            self.load(launcherUrl="http://launcher.example.com")
        self.load(launcherUrl="http://localhost:3003")

    def test_paperclip_must_be_loopback(self):
        for url in ("http://10.0.0.5:3100", "http://127.0.0.1.evil.example"):
            with self.assertRaises(bridge.BridgeError):
                self.load(paperclipUrl=url)

    def test_invalid_settings_are_rejected(self):
        for overrides in ({"enabled": "false"}, {"maxNewTasksPerDay": True},
                          {"maxNewTasksPerDay": -1}, {"roles": ["writer"]},
                          {"clients": {"one": "shared", "two": "shared"}},
                          {"launcherUrl": "https://user@example.com"},
                          {"companyId": "co/other"}):
            with self.subTest(overrides=overrides), self.assertRaises(bridge.BridgeError):
                self.load(**overrides)


class ClientTests(unittest.TestCase):
    def capture(self, call, reply):
        seen = []

        def fake_urlopen(request, timeout):
            body = json.loads(request.data) if request.data else None
            seen.append((request.get_method(), request.full_url, body, request.headers.get("Authorization")))
            return FakeResponse(json.dumps(reply).encode("utf-8"))

        with mock.patch.object(bridge.urllib.request, "urlopen", fake_urlopen):
            result = call()
        return seen, result

    def test_launcher_requests(self):
        launcher = bridge.Launcher("https://l.example.com/", "key")
        seen, tasks = self.capture(launcher.tasks, {"data": [{"id": "t"}]})
        self.assertEqual(tasks, [{"id": "t"}])
        self.assertEqual(seen[0], ("GET", "https://l.example.com/api/bridge/tasks", None, "Bearer key"))
        seen, _ = self.capture(lambda: launcher.comment("t", "hi"), {"data": {}})
        self.assertEqual(seen[0][:3], ("POST", "https://l.example.com/api/bridge/tasks/t/comments", {"content": "hi"}))
        seen, _ = self.capture(lambda: launcher.set_status("t", "Review"), {"data": {}})
        self.assertEqual(seen[0][:3], ("PATCH", "https://l.example.com/api/bridge/tasks/t/status", {"status": "Review"}))

    def test_paperclip_requests(self):
        paperclip = bridge.Paperclip("http://127.0.0.1:3100", None, "co-1")
        comments = [{"id": "b", "createdAt": "2"}, {"id": "a", "createdAt": "1"}]
        seen, result = self.capture(lambda: paperclip.comments("i"), comments)
        self.assertEqual([c["id"] for c in result], ["a", "b"])
        self.assertIsNone(seen[0][3])
        seen, _ = self.capture(lambda: paperclip.issues("p"), [])
        self.assertEqual(seen[0][1], "http://127.0.0.1:3100/api/companies/co-1/issues?projectId=p&limit=500")
        seen, _ = self.capture(lambda: paperclip.create({"title": "x"}), {})
        self.assertEqual(seen[0][:3], ("POST", "http://127.0.0.1:3100/api/companies/co-1/issues", {"title": "x"}))
        seen, _ = self.capture(lambda: paperclip.add_comment("i", "more", "req-1"), {})
        self.assertEqual(seen[0][2], {"body": "more", "reopen": True, "clientRequestId": "req-1"})
        seen, _ = self.capture(lambda: paperclip.reopen("i"), {})
        self.assertEqual(seen[0][:3], ("PATCH", "http://127.0.0.1:3100/api/issues/i", {"status": "todo"}))
        seen, _ = self.capture(lambda: paperclip.cancel("i"), {})
        self.assertEqual(seen[0][:3], ("PATCH", "http://127.0.0.1:3100/api/issues/i", {"status": "cancelled"}))

    def test_http_error_hides_token_and_body(self):
        def failing(request, timeout):
            raise urllib.error.HTTPError(request.full_url, 500, "boom", {}, io.BytesIO(b"secret task text"))

        with mock.patch.object(bridge.urllib.request, "urlopen", failing):
            with self.assertRaises(bridge.BridgeError) as caught:
                bridge.request_json("https://l.example.com", "tok-123", "GET", "/api/x")
        self.assertIn("500", str(caught.exception))
        self.assertNotIn("tok-123", str(caught.exception))
        self.assertNotIn("secret", str(caught.exception))


def task(status="Backlog", tags=("ai:writer",), comments=(), tid="t1", client="client-1"):
    return {"id": tid, "title": "Title", "description": "Body", "tags": list(tags), "status": status,
            "client_id": client, "comments": list(comments)}


def note(content, at, is_bridge=False):
    return {"id": at, "content": content, "created_at": at, "is_bridge": is_bridge}


class FakeLauncher:
    def __init__(self, *tasks):
        self.list, self.writes = list(tasks), []

    def tasks(self):
        return self.list

    def comment(self, task_id, content):
        self.writes.append(("comment", task_id, content))

    def set_status(self, task_id, status):
        self.writes.append(("status", task_id, status))


class FakePaperclip:
    def __init__(self, issues=(), comments=()):
        self.store = {issue["id"]: issue for issue in issues}
        self.thread, self.writes = list(comments), []

    def issues(self, project_id):
        return [i for i in self.store.values() if i.get("projectId") == project_id]

    def get(self, issue_id):
        return self.store[issue_id]

    def comments(self, issue_id):
        return self.thread

    def create(self, body):
        self.writes.append(("create", body))
        return {"id": "new-issue", **body}

    def add_comment(self, issue_id, body, request_id):
        self.writes.append(("comment", issue_id, body, request_id))
        return {"createdAt": "5"}

    def cancel(self, issue_id):
        self.writes.append(("cancel", issue_id))

    def reopen(self, issue_id):
        self.writes.append(("reopen", issue_id))


def issue(status="todo", iid="iss-1", marker="t1"):
    return {"id": iid, "projectId": "project-1", "status": status, "assigneeAgentId": "agent-1",
            "description": f"Body\n\nlauncher-task:{marker}"}


def reply(cid, body, at, agent="agent-1"):
    return {"id": cid, "body": body, "createdAt": at, "authorAgentId": agent}


def entry(phase="working", requested=None, sent=(), claimed=True, project="project-1"):
    record = {"issueId": "iss-1", "projectId": project, "phase": phase, "requestedAt": requested,
              "claimed": claimed, "sent": list(sent)}
    return {"tasks": {"t1": record}, "created": {}}


def run(launcher, paperclip, state=None, apply=True, save=lambda s: None, **cfg):
    state = {} if state is None else state
    actions = bridge.run_once({**GOOD_CONFIG, **cfg}, state, launcher, paperclip, apply, "2026-12-22", save)
    return state, actions


class PickUpTests(unittest.TestCase):
    def test_tagged_backlog_task_creates_issue_then_moves(self):
        launcher, paperclip = FakeLauncher(task()), FakePaperclip()
        state, _ = run(launcher, paperclip)
        body = paperclip.writes[0][1]
        self.assertEqual((body["status"], body["projectId"], body["assigneeAgentId"], body["title"]),
                         ("todo", "project-1", "agent-1", "Title"))
        self.assertTrue(body["description"].startswith("launcher-task:t1\n"))
        self.assertEqual(launcher.writes, [("status", "t1", "In Progress")])
        self.assertEqual(state["tasks"]["t1"]["issueId"], "new-issue")

    def test_unclear_tasks_are_skipped_with_a_reason(self):
        for bad in (task(tags=("ai:writer", "ai:other")), task(tags=("ai:nobody",)), task(client="unlisted")):
            launcher, paperclip = FakeLauncher(bad), FakePaperclip()
            _, actions = run(launcher, paperclip)
            self.assertEqual((launcher.writes, paperclip.writes), ([], []))
            self.assertIn("skipped t1", actions[0])

    def test_daily_limit(self):
        paperclip = FakePaperclip()
        run(FakeLauncher(task(), task(tid="t2")), paperclip, maxNewTasksPerDay=1)
        self.assertEqual(len(paperclip.writes), 1)

    def test_lost_state_adopts_marker_issue(self):
        launcher, paperclip = FakeLauncher(task()), FakePaperclip([issue("in_progress")])
        state, _ = run(launcher, paperclip)
        self.assertEqual(paperclip.writes, [])
        self.assertEqual(state["tasks"]["t1"]["issueId"], "iss-1")
        state, _ = run(FakeLauncher(task("Review")), FakePaperclip([issue("done")]))
        self.assertEqual(state["tasks"]["t1"]["phase"], "submitted")
        launcher, paperclip = FakeLauncher(task("In Progress")), FakePaperclip([issue("cancelled")])
        state, _ = run(launcher, paperclip)
        self.assertEqual((launcher.writes, paperclip.writes, state["tasks"]), ([], [], {}))

    def test_backlog_does_not_adopt_a_finished_issue(self):
        paperclip = FakePaperclip([issue("done")])
        run(FakeLauncher(task()), paperclip)
        self.assertEqual(paperclip.writes[0][0], "create")

    def test_dry_run_and_off_switch_write_nothing(self):
        saved = []
        launcher, paperclip = FakeLauncher(task()), FakePaperclip()
        state, actions = run(launcher, paperclip, apply=False, save=saved.append)
        self.assertEqual((launcher.writes, paperclip.writes, saved, state), ([], [], [], {}))
        self.assertTrue(actions[0].startswith("would "))
        launcher = mock.Mock()
        run(launcher, mock.Mock(), enabled=False)
        self.assertEqual(launcher.mock_calls, [])

    def test_long_arabic_and_emoji_draft_is_split_safely(self):
        text = ("مرحبا 🎉 " * 2800)[:25000].strip()
        parts = bridge.split_draft(text, "c1")
        self.assertTrue(all(len(p.encode("utf-16-le")) // 2 <= 10000 for p in parts))
        self.assertEqual("".join(p.rsplit("\n\n[draft ", 1)[0] for p in parts), text)
        self.assertTrue(parts[0].endswith(f"[draft c1 1/{len(parts)}]"))


class DraftTests(unittest.TestCase):
    def test_finished_issue_posts_agent_draft(self):
        for status in ("done", "in_review"):
            launcher = FakeLauncher(task("In Progress"))
            paperclip = FakePaperclip([issue(status)], [reply("c1", "Draft", "1"), reply("c2", "Human", "2", None)])
            state, _ = run(launcher, paperclip, entry())
            self.assertEqual(launcher.writes, [("comment", "t1", "Draft\n\n[draft c1 1/1]"), ("status", "t1", "Review")])
            self.assertEqual(state["tasks"]["t1"]["phase"], "submitted")

    def test_posted_parts_are_not_repeated(self):
        launcher = FakeLauncher(task("In Progress", comments=[note("Draft\n\n[draft c1 1/1]", "1", True)]))
        run(launcher, FakePaperclip([issue("done")], [reply("c1", "Draft", "1")]), entry())
        self.assertEqual(launcher.writes, [("status", "t1", "Review")])

    def test_failures_are_reported_once(self):
        cases = [("done", "no draft was produced"), ("blocked", "blocked"), ("cancelled", "cancelled")]
        for status, reason in cases:
            launcher, paperclip = FakeLauncher(task("In Progress")), FakePaperclip([issue(status)])
            state, _ = run(launcher, paperclip, entry())
            self.assertTrue(launcher.writes[0][2].startswith("AI could not complete this task:"))
            self.assertIn(reason, launcher.writes[0][2])
            self.assertEqual(launcher.writes[1], ("status", "t1", "Backlog"))
            self.assertEqual(paperclip.writes, [] if status == "cancelled" else [("cancel", "iss-1")])
            self.assertEqual(state["tasks"]["t1"]["phase"], "blocked")
            again = FakeLauncher(task())
            run(again, FakePaperclip(), state)
            self.assertEqual(again.writes, [])

    def test_change_request_goes_to_same_issue(self):
        comments = [note("old", "0"), note("Draft\n\n[draft c1 1/1]", "1", True), note("shorter please", "2")]
        launcher, paperclip = FakeLauncher(task("In Progress", comments=comments)), FakePaperclip([issue("done")])
        state, _ = run(launcher, paperclip, entry("submitted", sent=["0"]))
        self.assertEqual(paperclip.writes[0], ("reopen", "iss-1"))
        _, issue_id, body, request_id = paperclip.writes[1]
        self.assertEqual((issue_id, request_id), ("iss-1", str(bridge.uuid.uuid5(bridge.uuid.NAMESPACE_URL, "t12"))))
        self.assertIn("shorter please", body)
        self.assertNotIn("old", body)
        record = state["tasks"]["t1"]
        self.assertEqual((record["phase"], record["requestedAt"], record["sent"]), ("working", "5", ["0", "2"]))

    def test_no_new_comment_means_nothing_happens(self):
        comments = [note("Draft\n\n[draft c1 1/1]", "1", True)]
        launcher, paperclip = FakeLauncher(task("In Progress", comments=comments)), FakePaperclip([issue("done")])
        run(launcher, paperclip, entry("submitted"))
        self.assertEqual((launcher.writes, paperclip.writes), ([], []))

    def test_revision_posts_only_a_newer_draft(self):
        launcher = FakeLauncher(task("In Progress"))
        paperclip = FakePaperclip([issue("done")], [reply("c1", "One", "1"), reply("c2", "Two", "6")])
        run(launcher, paperclip, entry(requested="5"))
        self.assertIn("Two", launcher.writes[0][2])

    def test_third_change_request_stops(self):
        comments = [note(f"D\n\n[draft c{n} 1/1]", str(n), True) for n in (1, 2, 3)] + [note("again", "4")]
        launcher, paperclip = FakeLauncher(task("In Progress", comments=comments)), FakePaperclip([issue("done")])
        state, _ = run(launcher, paperclip, entry("submitted"))
        self.assertEqual(launcher.writes, [("comment", "t1", "Two revision rounds used. A person needs to take over.")])
        self.assertEqual((paperclip.writes, state["tasks"]["t1"]["phase"]), ([], "stopped"))

    def test_vanished_task_is_cancelled_and_dropped(self):
        paperclip = FakePaperclip([issue()])
        state, _ = run(FakeLauncher(), paperclip, entry())
        self.assertEqual((paperclip.writes, state["tasks"]), ([("cancel", "iss-1")], {}))
        paperclip = FakePaperclip([issue("done")])
        run(FakeLauncher(), paperclip, entry("submitted"))
        self.assertEqual(paperclip.writes, [])

    def test_one_failing_task_does_not_stop_the_rest(self):
        class Flaky(FakeLauncher):
            def set_status(self, task_id, status):
                if task_id == "t1":
                    raise bridge.BridgeError("PATCH failed")
                super().set_status(task_id, status)

        launcher = Flaky(task(), task(tid="t2"))
        _, actions = run(launcher, FakePaperclip())
        self.assertEqual(launcher.writes, [("status", "t2", "In Progress")])
        self.assertTrue(any("PATCH failed" in a for a in actions))


class ReviewFindingTests(unittest.TestCase):
    def test_assignment_changes_block_draft_and_revision_transfers(self):
        for phase in ("working", "submitted"):
            for changed in ({"projectId": "other"}, {"assigneeAgentId": "other"}, {"description": "unrelated"}):
                with self.subTest(phase=phase, changed=changed):
                    launcher = FakeLauncher(task("In Progress", comments=[note("revision", "2")]))
                    paperclip = FakePaperclip([{**issue("done"), **changed}], [reply("c1", "draft", "1")])
                    state, actions = run(launcher, paperclip, entry(phase))
                    self.assertEqual((launcher.writes, paperclip.writes), ([], []))
                    self.assertEqual(state["tasks"]["t1"]["phase"], "stopped")
                    self.assertIn("identity", actions[0])

    def test_unsafe_recovery_does_not_create_or_claim(self):
        for issues in ([issue(), issue(iid="second")], [{**issue(), "assigneeAgentId": "wrong"}],
                       [issue(iid=f"i{i}", marker=f"other-{i}") for i in range(500)]):
            launcher, paperclip = FakeLauncher(task()), FakePaperclip(issues)
            _, actions = run(launcher, paperclip)
            self.assertEqual((launcher.writes, paperclip.writes), ([], []))
            self.assertTrue(actions[0].startswith("error"))

    def test_unconfirmed_create_stays_pending_without_replaying(self):
        state = entry("creating")
        launcher, paperclip = FakeLauncher(task()), FakePaperclip()
        for _ in range(2):
            run(launcher, paperclip, state)
        self.assertEqual(state["tasks"]["t1"]["phase"], "creating")
        self.assertEqual((launcher.writes, paperclip.writes), ([], []))

    def test_two_clients_route_to_distinct_projects(self):
        launcher = FakeLauncher(task(), task(tid="t2", client="client-2"))
        paperclip = FakePaperclip()
        run(launcher, paperclip, clients={"client-1": "project-1", "client-2": "project-2"})
        self.assertEqual([body["projectId"] for _, body in paperclip.writes], ["project-1", "project-2"])

    def test_changed_role_on_pending_create_leaves_both_systems_untouched(self):
        state = entry("creating")
        state["tasks"]["t1"].update(role="writer", agentId="agent-1")
        launcher = FakeLauncher(task(tags=("ai:other",)))
        paperclip = FakePaperclip([issue()])
        _, actions = run(launcher, paperclip, state, roles={"writer": "agent-1", "other": "agent-2"})
        self.assertEqual((launcher.writes, paperclip.writes), ([], []))
        self.assertIn("assignment identity changed", actions[0])

    def test_daily_limit_uses_cairo_midnight_in_winter_and_summer(self):
        for month, hour in ((1, 22), (7, 21)):
            midnight = bridge.datetime.datetime(2026, month, 1, hour, tzinfo=bridge.datetime.timezone.utc)
            self.assertEqual(bridge.cairo_day(midnight), f"2026-{month:02}-02")
            self.assertEqual(bridge.cairo_day(midnight - bridge.datetime.timedelta(seconds=1)),
                             f"2026-{month:02}-01")

    def test_retry_preserves_revision_batch_when_more_comments_arrive(self):
        class Interrupted(FakePaperclip):
            def add_comment(self, *args):
                super().add_comment(*args)
                raise bridge.BridgeError("reply lost")

        state = entry("submitted")
        launcher = FakeLauncher(task("In Progress", comments=[note("first", "2")]))
        first = Interrupted([issue("done")])
        run(launcher, first, state)
        launcher.list[0]["comments"].append(note("later", "3"))
        second = FakePaperclip([issue("todo")])
        run(launcher, second, state)
        self.assertEqual(first.writes[-1], second.writes[-1])
        self.assertEqual(state["tasks"]["t1"]["sent"], ["2"])

    def test_long_description_keeps_the_marker_first(self):
        paperclip = FakePaperclip()
        run(FakeLauncher({**task(), "description": "x" * 5000}), paperclip)
        self.assertEqual(paperclip.writes[0][1]["description"].splitlines()[0], "launcher-task:t1")

    def test_crash_during_create_adopts_even_a_finished_issue(self):
        saved = []

        class Crashing(FakePaperclip):
            def create(self, body):
                raise bridge.BridgeError("timed out")

        state, _ = run(FakeLauncher(task()), Crashing(), save=lambda s: saved.append(json.dumps(s)))
        self.assertEqual(json.loads(saved[0])["tasks"]["t1"]["phase"], "creating")
        old = issue("done", iid="old")
        fresh = issue("done")
        launcher = FakeLauncher(task())
        paperclip = FakePaperclip([old])
        run(launcher, paperclip, state)
        self.assertEqual((launcher.writes, paperclip.writes), ([], []))
        self.assertEqual(state["tasks"]["t1"]["phase"], "creating")

        fresh["description"] += "\nlauncher-attempt:" + state["tasks"]["t1"]["attemptId"]
        paperclip = FakePaperclip([old, fresh])
        state, _ = run(FakeLauncher(task()), paperclip, state)
        self.assertEqual(paperclip.writes, [])
        self.assertEqual(state["tasks"]["t1"]["issueId"], "iss-1")

    def test_changed_client_stops_the_old_work(self):
        launcher = FakeLauncher(task("In Progress", client="client-2", comments=[note("secret for B", "2")]))
        paperclip = FakePaperclip([issue()])
        state, _ = run(launcher, paperclip, entry(), clients={"client-1": "project-1", "client-2": "project-2"})
        self.assertEqual(paperclip.writes, [("cancel", "iss-1")])
        self.assertIn("client changed", launcher.writes[0][2])
        self.assertEqual(launcher.writes[1], ("status", "t1", "Backlog"))
        self.assertEqual(state["tasks"]["t1"]["phase"], "stopped")

    def test_moving_to_backlog_stops_the_work(self):
        launcher, paperclip = FakeLauncher(task("Backlog")), FakePaperclip([issue()])
        state, _ = run(launcher, paperclip, entry(claimed=True))
        self.assertEqual(paperclip.writes, [("cancel", "iss-1")])
        self.assertNotIn(("status", "t1", "In Progress"), launcher.writes)
        self.assertEqual(state["tasks"]["t1"]["phase"], "stopped")
        launcher = FakeLauncher(task("Backlog"))
        run(launcher, FakePaperclip([issue()]), entry(claimed=False))
        self.assertEqual(launcher.writes, [("status", "t1", "In Progress")])

    def test_comments_present_at_pick_up_are_sent(self):
        paperclip = FakePaperclip()
        state, _ = run(FakeLauncher(task(comments=[note("in Arabic please", "1")])), paperclip)
        self.assertIn("in Arabic please", paperclip.writes[0][1]["description"])
        self.assertEqual(state["tasks"]["t1"]["sent"], ["1"])

    def test_comment_written_while_working_is_not_lost(self):
        comments = [note("add a hashtag", "2"), note("Draft\n\n[draft c1 1/1]", "3", True)]
        paperclip = FakePaperclip([issue("done")])
        run(FakeLauncher(task("In Progress", comments=comments)), paperclip, entry("submitted"))
        self.assertIn("add a hashtag", paperclip.writes[1][2])

    def test_failure_notice_is_not_repeated(self):
        posted = note("AI could not complete this task: no draft was produced.", "1", True)
        launcher = FakeLauncher(task("In Progress", comments=[posted]))
        run(launcher, FakePaperclip([issue("done")]), entry())
        self.assertEqual(launcher.writes, [("status", "t1", "Backlog")])


class CommandLineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.config = write_json(self.tmp.name, "launcher-bridge.json", GOOD_CONFIG)
        self.state = Path(self.tmp.name) / "launcher-bridge.state.json"
        self.lock = Path(self.tmp.name) / "launcher-bridge.lock"

    def main(self, *flags, run=None, env=None):
        run = run or mock.Mock(return_value=["done"])
        env = {"LAUNCHER_BRIDGE_KEY": "k"} if env is None else env
        with mock.patch.object(bridge, "run_once", run), mock.patch.dict(bridge.os.environ, env, clear=True), \
                mock.patch("sys.stdout", io.StringIO()), mock.patch("sys.stderr", io.StringIO()):
            return bridge.main(["--config", str(self.config), *flags]), run

    def test_first_run_has_empty_state_and_is_a_dry_run(self):
        code, run = self.main()
        self.assertEqual(code, 0)
        self.assertEqual(run.call_args.args[1], {})
        self.assertFalse(run.call_args.args[4])
        self.assertFalse(self.state.exists())
        self.assertFalse(self.lock.exists())

    def test_apply_flag_and_state_round_trip(self):
        bridge.save_state(self.state, {"tasks": {}})
        _, run = self.main("--apply")
        self.assertTrue(run.call_args.args[4])
        self.assertEqual(run.call_args.args[1], {"tasks": {}})

    def test_damaged_state_stops_and_is_left_alone(self):
        self.state.write_text("{broken", encoding="utf-8")
        code, run = self.main("--apply")
        self.assertEqual(code, 2)
        run.assert_not_called()
        self.assertEqual(self.state.read_text(encoding="utf-8"), "{broken")

    def test_missing_key_stops(self):
        code, run = self.main(env={})
        self.assertEqual(code, 2)
        run.assert_not_called()

    def test_second_run_waits_and_a_stale_lock_is_taken_over(self):
        self.lock.write_text("", encoding="utf-8")
        code, run = self.main("--apply")
        self.assertEqual(code, 0)
        run.assert_not_called()
        old = bridge.time.time() - 16 * 60
        bridge.os.utime(self.lock, (old, old))
        _, run = self.main("--apply")
        run.assert_called_once()
        self.assertFalse(self.lock.exists())

    def test_lock_is_removed_after_an_error(self):
        code, _ = self.main("--apply", run=mock.Mock(side_effect=bridge.BridgeError("down")))
        self.assertEqual(code, 2)
        self.assertFalse(self.lock.exists())


if __name__ == "__main__":
    unittest.main()
