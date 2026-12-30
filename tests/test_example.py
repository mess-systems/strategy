import subprocess
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/northstar-logistics"
NOTICE = "Invented example company; all figures and scenarios are synthetic and illustrative only."


class ExampleTests(unittest.TestCase):
    def test_public_cli(self):
        result = subprocess.run(
            [sys.executable, ROOT / "scripts/validate.py", "--public", EXAMPLE],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0 errors", result.stdout)

    def test_synthetic_notice_and_coverage(self):
        for file in EXAMPLE.iterdir():
            self.assertIn(NOTICE, "\n".join(file.read_text().splitlines()[:3]), file.name)
        strategy = (EXAMPLE / "strategy.md").read_text()
        priorities = yaml.safe_load((EXAMPLE / "traceability.yaml").read_text())["priorities"]
        self.assertIn(len(priorities), (4, 5))
        self.assertEqual({d for p in priorities for d in p["domains"]},
                         {"it", "data", "cybersecurity", "ai"})
        for p in priorities:
            self.assertGreater(len(p["domains"]), 1)
            self.assertIn(p["id"], strategy)
            for key in p["gap_refs"]:
                self.assertIn(key, strategy)

    def test_skill_metadata(self):
        path = ROOT / "skills/assemble-strategy/SKILL.md"
        _, header, body = path.read_text().split("---", 2)
        fields = yaml.safe_load(header)
        self.assertEqual(fields["name"], path.parent.name)
        self.assertTrue(40 <= len(fields["description"]) <= 1024)
        self.assertTrue(1 <= len(fields["compatibility"]) <= 500)
        self.assertEqual(fields["license"], "CC-BY-4.0")
        self.assertRegex(fields["metadata"]["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(fields["metadata"]["author"], "mess-systems")
        self.assertTrue(body.strip())
