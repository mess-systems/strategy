"""Use an independent draft so warnings in the worked example cannot break these tests."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

from scripts.validate import ROOT, validate


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.write("company-brief.yaml", {
            "company": {"name": "Test", "period": "2027", "profile": "Demo", "goals": ["Test"]},
            "baseline": dict.fromkeys(["it", "data", "cybersecurity", "ai"], "Pilot"),
            "constraints": ["Time"], "assumptions": [], "public-ok": True,
        })
        self.priority = {
            "id": "P1", "title": "Pilot", "domains": ["it"], "owner": "Lead",
            "source_refs": ["diagnosis.md"], "metric": "Time", "first_step": "Measure",
            "target_value": "TBD", "target_approved_by": None, "value_model_ref": None,
            "links": {"capabilities": ["M-IAM"], "requirements": ["T-IAM-008"],
                      "blueprints": ["data-sql-access"], "tech_radar": ["openbao"]},
            "gap_refs": ["GAP-001"],
        }
        self.trace = {"priorities": [self.priority]}
        self.write("gaps.yaml", {"gaps": [{
            "id": "GAP-001", "priority_id": "P1", "domain": "it", "severity": "low",
            "missing_artifact_type": "value_model", "target_repo": "finance", "description": "Cost",
        }]})
        for name in ("options.md", "diagnosis.md", "environment.md"):
            (self.folder / name).write_text("[Source](https://example.org/)")
        self.strategy = self.folder / "strategy.md"
        self.strategy.write_text(
            "---\npublic-ok: true\n---\n[Source](https://example.org/)\n## 5. Outcome metrics\n"
            "| ID | Target |\n|---|---|\n| P1 | TBD |\n## 6. Gaps\nGAP-001\n"
        )

    def read(self, name):
        return yaml.safe_load((self.folder / name).read_text())

    def write(self, name, data):
        (self.folder / name).write_text(yaml.safe_dump(data, allow_unicode=True))

    def check(self, expected=None, **kwargs):
        self.write("traceability.yaml", self.trace)
        groups = validate(self.folder, **kwargs)
        errors = [msg for messages in groups.values() for msg in messages]
        if expected is None:
            self.assertEqual(errors, [])
        else:
            self.assertIn(expected, "\n".join(errors))

    def test_required_fields(self):
        for field in ("owner", "domains", "metric", "first_step", "source_refs"):
            with self.subTest(field=field):
                original = self.priority.pop(field)
                self.check(field)
                self.priority[field] = [] if isinstance(original, list) else "  "
                self.check(field)
                self.priority[field] = original

    def test_schema_and_duplicate_keys(self):
        brief = self.read("company-brief.yaml")
        del brief["baseline"]["data"]
        self.write("company-brief.yaml", brief)
        self.check("baseline.data")
        (self.folder / "company-brief.yaml").write_text("company: {}\ncompany: {}\n")
        self.check("invalid YAML")

    def test_sources(self):
        for ref in ["not a reference", "missing.md", "../outside.md", "https://", "https://."]:
            with self.subTest(ref=ref):
                self.priority["source_refs"] = [ref]
                self.check("source_refs")
        self.priority["source_refs"] = ["diagnosis.md#operations", "https://www.postgresql.org/"]
        self.check()

    def test_targets(self):
        del self.priority["target_approved_by"]
        for target in (0, 12.5, "30%", "2027-03-01", "next quarter"):
            with self.subTest(target=target):
                self.priority["target_value"] = target
                self.check("target_approved_by")
        for target in ("TBD", "Требует утверждения"):
            self.priority["target_value"] = target
            self.priority["target_approved_by"] = None
            self.strategy.write_text(self.strategy.read_text().replace("TBD", target))
            self.check()
        self.priority.update(target_value=10, target_approved_by="  ")
        self.check("target_approved_by")

    def test_broken_catalog_links_even_with_unrelated_gap(self):
        for kind, refs in self.priority["links"].items():
            with self.subTest(kind=kind):
                for bad in (["unknown"], refs + ["unknown"], ["GAP-001"], []):
                    self.priority["links"][kind] = bad
                    self.check(f"links.{kind}")
                self.priority["links"][kind] = refs

    def test_gap_must_match_priority_type_and_domain(self):
        gaps = self.read("gaps.yaml")
        gap = gaps["gaps"][0]
        gap["missing_artifact_type"] = "blueprint"
        self.priority.update(value_model_ref="options.md")
        self.priority["links"]["blueprints"] = ["GAP-001"]
        for key, value in (("priority_id", "P2"), ("domain", "ai"),
                           ("missing_artifact_type", "requirement"), ("id", "GAP-999")):
            with self.subTest(key=key):
                original = gap[key]
                gap[key] = value
                self.write("gaps.yaml", gaps)
                self.check("links.blueprints")
                gap[key] = original
        self.write("gaps.yaml", gaps)
        self.priority["links"]["blueprints"] = []
        self.check()

    def test_missing_value_model(self):
        pilot = self.priority
        pilot["gap_refs"] = []
        self.write("gaps.yaml", {"gaps": []})
        self.strategy.write_text(self.strategy.read_text().replace("GAP-001", ""))
        del pilot["value_model_ref"]
        self.check("value_model_ref")
        pilot["value_model_ref"] = "invented"
        self.check("value_model_ref")
        pilot["value_model_ref"] = "options.md#pilot-economics"
        self.check()

    def test_orphan_gap_and_duplicate_ids(self):
        self.priority.update(value_model_ref="options.md", gap_refs=[])
        self.check("GAP-001 missing")
        self.trace["priorities"].append(self.priority)
        self.check("duplicate priority")
        gaps = self.read("gaps.yaml")
        gaps["gaps"].append(gaps["gaps"][0])
        self.write("gaps.yaml", gaps)
        self.check("duplicate gap")

    def test_missing_source_per_finding(self):
        for name in ("environment.md", "strategy.md"):
            path = self.folder / name
            original = path.read_text()
            for bad in ("[Fact] No URL", "[Факт] [ссылка](http://example.org)",
                        "[Fact] https://example.org", "[Fact] [bad](https://.)"):
                with self.subTest(name=name, bad=bad):
                    path.write_text(original + "\n" + bad)
                    self.check("Markdown HTTPS")
            path.write_text("# Empty\n")
            self.check("missing Markdown HTTPS")
            path.write_text(original)

    def test_assumptions_in_both_languages(self):
        for name in ("environment.md", "strategy.md"):
            path = self.folder / name
            original = path.read_text()
            for tag, claim in (("[Assumption]", "Assumed volume"), ("[Допущение]", "Не проверено")):
                path.write_text(original + "\n" + claim)
                self.check("add [Assumption]")
                path.write_text(original + f"\n{tag} {claim}")
                self.check()

    def test_public_flags_and_custom_suffix(self):
        brief = self.read("company-brief.yaml")
        path = self.folder / "strategy.md"
        public = path.read_text()
        path.write_text(public.replace("public-ok: true", "public-ok: false"))
        extra = self.folder / "attachments"
        extra.mkdir()
        (extra / "note.txt").write_text("test." + "internal")
        self.check("internal hostname")
        brief["public-ok"] = False
        self.write("company-brief.yaml", brief)
        self.check()
        self.check("internal hostname", public=True)
        path.write_text(public)
        self.check("internal hostname")
        (extra / "note.txt").write_text("test." + "example")
        self.check()
        self.check("internal hostname", suffixes=[".example"])

    def test_public_privacy_categories(self):
        for octets in [(10, 1, 2, 3), (172, 16, 0, 1), (172, 31, 1, 2), (192, 168, 1, 1)]:
            (self.folder / "notes.txt").write_text(".".join(map(str, octets)))
            self.check("private IPv4")
        for sample, label in [
            ("ghp_" + "x" * 36, "token"),
            ("api_key" + "=synthetic", "credential"),
            ("-----BEGIN " + "OPENSSH PRIVATE KEY-----", "private key"),
            ("test." + "local", "internal hostname"),
            ("test." + "lab", "internal hostname"),
            ("https://" + "demo:" + "synthetic" + "@example.org", "URL credentials"),
            ("C:" + "\\Users\\demo", "home path"),
            *[(prefix + "." + "X" * 24, "OpenBao token") for prefix in "sbr"],
            *[("/" + root + "/demo", "home path") for root in ("home", "Users")],
        ]:
            (self.folder / "notes.txt").write_text(sample)
            self.check(label)

    def cli(self, *args):
        self.write("traceability.yaml", self.trace)
        return subprocess.run(
            [sys.executable, ROOT / "scripts/validate.py", self.folder, *args],
            capture_output=True, text=True,
        )

    def test_observe_and_strict_collect_the_same_findings(self):
        del self.priority["owner"]
        self.priority.update(source_refs=[], target_value=42, metric="", first_step="", gap_refs=[])
        self.priority["links"]["requirements"] = ["unknown"]
        self.strategy.write_text(self.strategy.read_text() + "Unverified volume\n")
        observe = self.cli()
        strict = self.cli("--strict")
        self.assertEqual(observe.returncode, 0, observe.stderr)
        self.assertEqual(strict.returncode, 1)
        self.assertIn("observe", observe.stdout)
        self.assertIn("strict", strict.stdout)
        self.assertEqual(observe.stderr.replace("warning [", "error ["), strict.stderr)
        for check in ("schema", "targets", "catalog", "gaps", "assumptions", "consistency"):
            self.assertIn(f"warning [{check}]", observe.stderr)
        self.assertRegex(observe.stderr, r"traceability.yaml:\d+ .*owner")
        self.assertIn("strategy.md:11:", observe.stderr)

    def test_templates_and_consistency(self):
        for language, pending in (("en", "TBD"), ("ru", "Требует утверждения")):
            with self.subTest(language=language):
                template = (ROOT / f"templates/strategy-template.{language}.md").read_text()
                template = template.replace("P1 → P2", "P1")
                self.priority["target_value"] = pending
                self.strategy.write_text(template)
                self.check()
                self.strategy.write_text(template.replace(f"| {pending} |", "| 42 |"))
                self.check("target_value")
        self.strategy.write_text(self.strategy.read_text().replace("P1", "P2") + "GAP-123\n")
        self.check("P2 missing from traceability.yaml")
        self.check("priority ID missing from strategy.md")
        self.check("GAP-123 missing from gaps.yaml")

    def test_file_failures_in_observe(self):
        self.priority["source_refs"] = ["../outside.md"]
        self.assertEqual(self.cli().returncode, 1)
        self.priority["source_refs"] = ["diagnosis.md"]
        self.strategy.write_text("[outside](../outside.md)")
        self.assertEqual(self.cli().returncode, 1)
        self.strategy.unlink()
        self.assertEqual(self.cli().returncode, 1)
        self.strategy.symlink_to(ROOT / "README.md")
        self.assertIn("outside the strategy folder", self.cli().stderr)

    def test_public_leak_fails_both_modes_without_echo(self):
        sample = "s." + "X" * 24
        (self.folder / "notes.txt").write_text(sample)
        for flags in ((), ("--strict",)):
            result = self.cli("--public", *flags)
            self.assertEqual(result.returncode, 1)
            self.assertIn("notes.txt:1: possible OpenBao token", result.stderr)
            self.assertNotIn(sample, result.stdout + result.stderr)

    def test_cli_fails_without_echoing_secret_or_yaml(self):
        sample = "github_pat_" + "X" * 60
        (self.folder / "gaps.yaml").write_text("gaps: [" + sample)
        result = self.cli("--public")
        self.assertEqual(result.returncode, 1)
        self.assertIn("invalid YAML", result.stderr)
        self.assertIn("gaps.yaml:1: possible token", result.stderr)
        self.assertNotIn(sample, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
