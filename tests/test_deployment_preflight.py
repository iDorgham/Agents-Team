from __future__ import annotations

import contextlib
import http.server
import importlib.util
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = ROOT / "scripts" / "deploy-paperclip-departments.py"
SPEC = importlib.util.spec_from_file_location("deploy_paperclip_departments", SCRIPT_PATH)
assert SPEC and SPEC.loader

deployer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(deployer)


class FakePaperclipHandler(http.server.BaseHTTPRequestHandler):
    get_paths: list[str] = []
    mutations: list[tuple[str, str]] = []

    def do_GET(self) -> None:
        type(self).get_paths.append(self.path)
        payload: object
        if self.path == "/api/companies":
            payload = [{"id": "company-test", "name": "MediaBubble Test"}]
        elif self.path in {
            "/api/companies/company-test/skills",
            "/api/companies/company-test/agents",
        }:
            payload = []
        else:
            self.send_error(404)
            return
        body = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        type(self).mutations.append(("POST", self.path))
        self.send_error(403, "dry-run test forbids mutation")

    def do_PATCH(self) -> None:
        type(self).mutations.append(("PATCH", self.path))
        self.send_error(403, "dry-run test forbids mutation")

    def log_message(self, format: str, *args: object) -> None:
        return


class LiveDryRunTests(unittest.TestCase):
    def setUp(self) -> None:
        FakePaperclipHandler.get_paths = []
        FakePaperclipHandler.mutations = []
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), FakePaperclipHandler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def test_live_dry_run_reads_live_inventory_but_simulates_all_ten_departments(self) -> None:
        api_url = f"http://127.0.0.1:{self.server.server_port}"
        with tempfile.TemporaryDirectory() as temp_dir:
            receipt_path = Path(temp_dir) / "deployment-state.json"
            argv = [
                "deploy-paperclip-departments.py",
                "--config-root",
                str(ROOT / "departments"),
                "--api-url",
                api_url,
                "--phase",
                "all",
                "--provider",
                "test-provider",
                "--model",
                "test-model",
                "--live-dry-run",
                "--state-file",
                str(receipt_path),
            ]
            output = io.StringIO()
            with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                exit_code = deployer.main()

            self.assertEqual(exit_code, 0, output.getvalue())
            receipt = json.loads(receipt_path.read_text(encoding="utf-8"))

        self.assertTrue(receipt["dryRun"])
        self.assertEqual(receipt["companyId"], "company-test")
        self.assertEqual(len(receipt["agents"]), 38)
        self.assertEqual(len({agent["departmentId"] for agent in receipt["agents"]}), 10)
        self.assertTrue(all(agent["status"] == "dry_run" for agent in receipt["agents"]))
        self.assertEqual(
            set(FakePaperclipHandler.get_paths),
            {
                "/api/companies",
                "/api/companies/company-test/skills",
                "/api/companies/company-test/agents",
            },
        )
        self.assertEqual(FakePaperclipHandler.mutations, [])

    def test_missing_or_auto_provider_and_model_are_refused(self) -> None:
        base = ["deploy-paperclip-departments.py", "--phase", "foundation", "--dry-run"]
        cases = [
            base,  # no provider, no model
            base + ["--provider", "auto", "--model", "test-model"],  # 'auto' refused
            base + ["--provider", "test-provider"],  # model missing
            base + ["--provider", "test-provider", "--model", " AuTo "],
            base + ["--provider", "test-provider", "--model", "   "],
            base + ["--provider", "  ", "--model", "test-model"],
        ]
        for argv in cases:
            with self.subTest(argv=argv[1:]):
                output = io.StringIO()
                with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                    with self.assertRaises(SystemExit) as raised:
                        deployer.main()
                self.assertEqual(raised.exception.code, 2)

    @unittest.skipUnless(shutil.which("pwsh"), "PowerShell 7 unavailable")
    def test_powershell_rejects_unpinned_settings_before_receipt(self):
        with tempfile.TemporaryDirectory() as folder:
            receipt = Path(folder) / "unexpected.json"
            for provider, model, field in (("p", " AuTo ", "Model"), ("p", " ", "Model"),
                                           (" AUTO ", "m", "Provider"), (" ", "m", "Provider")):
                with self.subTest(provider=provider, model=model):
                    result = subprocess.run(
                        ["pwsh", "-NoProfile", "-NonInteractive", "-File", str(SCRIPT_PATH.with_suffix(".ps1")),
                         "-DryRun", "-Provider", provider, "-Model", model, "-StateFile", str(receipt)],
                        capture_output=True, timeout=30, cwd=ROOT,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(f"-{field} is required".encode(), result.stderr)
                    self.assertFalse(receipt.exists())

    def test_managed_skill_create_uploads_every_markdown_package_file(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            package = Path(temp_dir) / "demo-skill"
            templates = package / "templates"
            templates.mkdir(parents=True)
            (package / "SKILL.md").write_text("---\nname: demo\ndescription: demo skill\n---\n", encoding="utf-8")
            (templates / "handoff.md").write_text("# Handoff\n", encoding="utf-8")
            client = deployer.PaperclipClient("http://127.0.0.1:3100", dry_run=True)
            agent = {
                "skillSlug": "demo-skill",
                "skillAbsPath": package / "SKILL.md",
                "name": "Demo Skill",
                "departmentName": "Demo Department",
            }
            with mock.patch.object(client, "request", wraps=client.request) as request:
                deployer.ensure_company_skill(
                    client,
                    "company-test",
                    agent,
                    {},
                    "managed-api",
                    False,
                )

        patched_paths = {
            call.args[2]["path"]
            for call in request.call_args_list
            if call.args[0] == "PATCH"
        }
        self.assertEqual(patched_paths, {"SKILL.md", "templates/handoff.md"})


# Values accepted by Paperclip's createAgentSchema (2026.1117.0).
PAPERCLIP_ROLES = {"ceo", "cto", "cmo", "cfo", "security", "engineer", "designer", "pm", "qa",
                   "devops", "researcher", "general"}
PAPERCLIP_ICONS = {"bot", "shield", "eye", "target"}


class PayloadCompatibilityTests(unittest.TestCase):
    def deploy(self, existing):
        """Run a dry deployment against a fake inventory; return agent payloads and the receipt."""
        payloads = []

        def request(client, method, path, payload=None):
            if method == "GET":
                if path.endswith("/companies"):
                    return [{"id": "co"}]
                return existing if path.endswith("/agents") else []
            if path.endswith("/agent-hires"):
                payloads.append(payload)
            return {"id": "new-" + str(len(payloads))}

        with tempfile.TemporaryDirectory() as temp_dir:
            receipt = Path(temp_dir) / "state.json"
            argv = ["d", "--phase", "all", "--provider", "p", "--model", "m", "--live-dry-run",
                    "--state-file", str(receipt)]
            output = io.StringIO()
            with mock.patch.object(deployer.PaperclipClient, "request", request), \
                    mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(output):
                self.assertEqual(deployer.main(), 0, output.getvalue())
            return payloads, json.loads(receipt.read_text(encoding="utf-8"))

    def stored(self, payloads, metadata=True):
        """What Paperclip would list back for agents created from these payloads."""
        return [{"id": f"id-{n}", "name": p["name"], "role": p["role"],
                 "urlKey": p["name"].lower().replace(" ", "-"),
                 "metadata": p["metadata"] if metadata else None}
                for n, p in enumerate(payloads)]

    def test_every_agent_uses_accepted_role_and_icon(self):
        payloads, _ = self.deploy([])
        self.assertEqual(len(payloads), 38)
        self.assertEqual({p["role"] for p in payloads} - PAPERCLIP_ROLES, set())
        self.assertEqual({p["icon"] for p in payloads} - PAPERCLIP_ICONS, set())
        self.assertEqual(len({p["metadata"]["mediabubbleSlug"] for p in payloads}), 38)
        # No agent is given an executive role, which carries extra permissions.
        self.assertEqual({p["role"] for p in payloads} & {"ceo", "cto", "cmo", "cfo"}, set())

    def test_rerun_recognises_existing_agents_and_creates_none(self):
        first, _ = self.deploy([])
        for metadata in (True, False):
            payloads, receipt = self.deploy(self.stored(first, metadata))
            self.assertEqual(payloads, [], f"metadata={metadata}")
            self.assertEqual({a["status"] for a in receipt["agents"]}, {"existing"})

    def test_shared_role_does_not_count_as_a_match(self):
        payloads, _ = self.deploy([{"id": "x", "name": "Someone Else", "role": "qa", "urlKey": "someone-else"}])
        self.assertEqual(len(payloads), 38)

    def test_powershell_deployer_uses_the_same_roles_and_icons(self):
        script = (ROOT / "scripts" / "deploy-paperclip-departments.ps1").read_text(encoding="utf-8-sig")
        for name, expected in (("PaperclipRoles", deployer.PAPERCLIP_ROLE_BY_SLUG),
                               ("RoleIcons", deployer.ROLE_ICONS), ("RoleToolsets", deployer.ROLE_TOOLSETS)):
            block = script.split(f"${name} = @{{", 1)[1].split("}", 1)[0]
            self.assertEqual(dict(re.findall(r'"([^"]+)"\s*=\s*"([^"]+)"', block)), expected, name)
        self.assertIn("mediabubbleSlug", script)


if __name__ == "__main__":
    unittest.main()
