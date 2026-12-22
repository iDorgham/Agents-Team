import runpy
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checks = runpy.run_path(str(ROOT / "scripts/validate-department-packages.py"))


class PackageTests(unittest.TestCase):
    def test_malformed_manifest_reports_a_validation_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dept = root / "departments"
            dept.mkdir()
            index = dept / "INDEX.json"
            for value, problem in (
                ("[]", "expected a JSON object"),
                ('{"departments": [null]}', "departments must be a list of objects"),
                ('{"departments": [{}]}', "duplicate or invalid department id"),
            ):
                with self.subTest(value=value):
                    index.write_text(value, encoding="utf-8")
                    self.assertTrue(any(problem in error for error in checks["validate"](root)))
    def test_ai_service_packets(self):
        self.check_packet("product-business-analyst", "ai-opportunity-assessment-template",
                          ["Deterministic baseline", "Decision", "Human fallback"])
        self.check_packet("devops-ai-integration", "ai-service-design-template",
                          ["Retention", "Cost cap", "Rollback", "Unverified"])
        self.check_packet("ai-workflows-prompt-ops", "agent-evaluation-template",
                          ["Baseline", "Denominator", "Zero critical", "Synthetic", "Timeout"])

    def test_client_delivery_packets(self):
        self.check_packet("client-delivery-manager", "change-request-template",
                          ["Baseline version", "Scope impact", "Human decision", "Pending"])
        self.check_packet("client-delivery-manager", "support-follow-up-template",
                          ["Delivered version", "Severity", "Recurring", "Unsent draft"])

    def test_media_packets_and_timing(self):
        for slug, filename, required in [
            ("visual-art-direction", "image-prompt-packet-template",
             ["Crop", "Lighting", "Negative constraints", "Reject"]),
            ("motion-video-design", "video-shot-list-template",
             ["Shot ID", "Camera", "Continuity", "Caption", "Reject"]),
        ]:
            packet = self.check_packet(slug, filename, required + [
                "rights_status", "likeness_present: false", "approval_id:", "model_id:", "provider:"])
        # Synthetic 15-second sequence uses contiguous half-open intervals.
        rows = [line.split("|") for line in packet.splitlines() if line.startswith("| S0")]
        self.assertEqual(len(rows), 3)
        end = 0
        for row in rows:
            start, stop, duration = map(int, row[2:5])
            self.assertEqual(start, end)
            self.assertGreater(duration, 0)
            self.assertEqual(stop - start, duration)
            end = stop
        self.assertEqual(end, 15)

    def test_media_record_links_and_gates(self):
        guide = (ROOT / "docs/04-operations-and-sop/MEDIA-PRODUCTION-PIPELINE.md").read_text(encoding="utf-8")
        for name, fields in {
            "media-job-spec": ["estimate_usd", "cap_usd", "idempotency_key", "likeness_present: false",
                               "approval_id", "model_id", "source_refs"],
            "asset-manifest": ["asset_id", "checksum_sha256", "cost_actual_usd", "qa_status",
                               "creative_approval_id", "publish_approval_id"],
            "rights-record": ["source_id", "territory", "evidence_ref", "needs_license", "illustrative_only"],
        }.items():
            file = f"media/{name}-template.md"
            self.assertIn(file, guide)
            record = (ROOT / "docs/02-skills-and-templates" / file).read_text(encoding="utf-8")
            for field in fields + ["job_id", "client_project", "rights_status"]:
                self.assertIn(field, record)

    def test_website_and_arabic_packets(self):
        self.check_packet("product-ux-ui-design", "website-design-handoff-template",
                          ["Page ID", "Mobile", "Desktop", "RTL", "LTR", "Keyboard",
                           "Reduced motion", "Recovery", "Acceptance test"])
        self.check_packet("localization", "arabic-rtl-qa-template",
                          ["Egyptian Arabic", "Modern Standard Arabic", "RTL", "LTR",
                           "Severity", "Reviewer", "Price", "EGP", "غير", "٢٠٪"])

    def check_packet(self, slug, filename, required):
        path = next((ROOT / "departments").glob(f"*/skills/{slug}/templates/{filename}.md"))
        packet = path.read_text(encoding="utf-8")
        errors = []
        checks["check_header"](packet, slug, path, errors)
        self.assertEqual(errors, [])
        width = None
        for line in packet.splitlines():
            if line.startswith("|"):
                width = width or line.count("|")
                self.assertEqual(line.count("|"), width, line)
            else:
                width = None
        self.assertIn(f"templates/{path.name}", (path.parent.parent / "SKILL.md").read_text(encoding="utf-8"))
        for field in required:
            self.assertIn(field, packet, path.name)
        return packet

    def test_campaign_handoffs(self):
        concepts = self.check_packet("creative-brand-director", "concept-exploration-template",
                                     ["Evidence", "Human selection", "Refine", "Production risk"])
        for label in ("A", "B", "C"):
            self.assertEqual(concepts.count(f"| {label} |"), 1)
        self.check_packet("content-social-manager", "integrated-campaign-template",
                          ["Asset ID", "Concept ID", "Audience", "Channel", "Owner", "Due condition",
                           "Metric", "Decision rule", "Approval", "Guardrail"])

    def test_current_packages(self):
        self.assertEqual(checks["validate"](), [])

    def test_incomplete_header(self):
        errors = []
        checks["check_header"]('```yaml\nhandoff:\n  owner: "demo"\n  owner: "demo"\n```',
                               "demo", "demo.md", errors)
        self.assertIn("demo.md: missing executor", errors)
        self.assertIn("demo.md: duplicate owner", errors)
        self.assertIn("demo.md: missing acceptance_criteria", errors)

    def test_drift_and_missing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = root / "departments"
            shutil.copytree(ROOT / "departments", base, ignore=shutil.ignore_patterns("SOUL.md"))
            dept = base / "01-agency-governance"
            manifest = dept / "department.json"
            manifest.write_text(manifest.read_text(encoding="utf-8").replace(
                '"slug": "studio-orchestrator"', '"slug": "independent-qa-reviewer"'), encoding="utf-8")
            (base / "GLOBAL-OPERATING-RULES.md").write_text("changed", encoding="utf-8")
            skill = base / "05-branding-design/skills/brand-manager/SKILL.md"
            skill.write_text("\ufeff---\nslug: wrong\n---\n", encoding="utf-8")
            mirror = root / "docs/02-skills-and-templates/branding-design/brand-manager-template.md"
            mirror.parent.mkdir(parents=True)
            mirror.write_text("stale", encoding="utf-8")
            result = "\n".join(checks["validate"](root))
            for problem in ("duplicate or invalid slug", "SOUL.md", "shared rules differ",
                            "invalid name", "without BOM", "differs from"):
                self.assertIn(problem, result)
