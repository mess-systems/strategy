"""Mutate a copy of the worked example. Never write sensitive fixtures to the repository."""

import shutil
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
        shutil.copytree(ROOT / "examples/northstar-logistics", self.folder, dirs_exist_ok=True)
        self.trace = self.read("traceability.yaml")
        self.priority = self.trace["priorities"][0]

    def read(self, name):
        return yaml.safe_load((self.folder / name).read_text())

    def write(self, name, data):
        (self.folder / name).write_text(yaml.safe_dump(data, allow_unicode=True))

    def check(self, expected=None, **kwargs):
        self.write("traceability.yaml", self.trace)
        errors = validate(self.folder, **kwargs)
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
        gap = gaps["gaps"][2]
        for key, value in (("priority_id", "P2"), ("domain", "ai"),
                           ("missing_artifact_type", "requirement"), ("id", "GAP-999")):
            with self.subTest(key=key):
                original = gap[key]
                gap[key] = value
                self.write("gaps.yaml", gaps)
                self.check("links.blueprints")
                gap[key] = original
        self.write("gaps.yaml", gaps)
        self.trace["priorities"][2]["links"]["blueprints"] = []
        self.check()

    def test_missing_value_model(self):
        pilot = self.trace["priorities"][-1]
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
            *[("/" + root + "/demo", "home path") for root in ("home", "Users")],
        ]:
            (self.folder / "notes.txt").write_text(sample)
            self.check(label)

    def test_cli_fails_without_echoing_secret_or_yaml(self):
        sample = "github_pat_" + "X" * 60
        (self.folder / "gaps.yaml").write_text("gaps: [" + sample)
        result = subprocess.run(
            [sys.executable, ROOT / "scripts/validate.py", self.folder, "--public"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("gaps.yaml:1: possible token", result.stderr)
        self.assertNotIn(sample, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
