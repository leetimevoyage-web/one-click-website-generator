import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PackageContractTests(unittest.TestCase):
    def test_single_discoverable_entrypoint(self):
        entries = sorted(ROOT.rglob("SKILL.md"))
        self.assertEqual(entries, [ROOT / "SKILL.md"])

    def test_manifest_and_skill_identity_match(self):
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(manifest["name"], "one-click-website-generator")
        self.assertIn("name: one-click-website-generator", skill)

    def test_trigger_report_passes_every_case(self):
        report = json.loads((ROOT / "reports" / "trigger-eval.json").read_text(encoding="utf-8"))
        self.assertTrue(report["ok"])
        self.assertGreater(report["summary"]["total"], 0)
        self.assertEqual(report["summary"]["passed"], report["summary"]["total"])

    def test_publication_requires_explicit_approval(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Never deploy", skill)
        self.assertIn("explicit user approval", skill)


if __name__ == "__main__":
    unittest.main()
