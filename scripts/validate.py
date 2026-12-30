"""Validate a local strategy bundle without sending company data over the network."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
KINDS = {
    "capabilities": "capability",
    "requirements": "requirement",
    "blueprints": "blueprint",
    "tech_radar": "tech_radar",
}
PENDING = {"TBD", "Требует утверждения"}
MARKDOWN = ("environment.md", "diagnosis.md", "options.md", "strategy.md")
SCHEMAS = {
    name: Draft202012Validator(json.loads((ROOT / f"schema/{name}.schema.json").read_text()))
    for name in ("company-brief", "traceability", "gaps")
}
INDEX = yaml.safe_load((ROOT / "catalogs/mess-systems-index.yaml").read_text())
LINK = re.compile(r"\[[^\]\n]+\]\((https://[^\s)]+)\)")
ASSUMPTION = re.compile(
    r"\b(assum(?:e[ds]?|ing|ptions?)|unverified|unconfirmed|hypothesis|presumed|"
    r"допущени\w*|предполож\w*|предполага\w*|не\s?(?:проверен|подтвержд)\w*)\b", re.I
)
FACT = re.compile(r"\[(?:Fact|Факт)\]|(?:external (?:fact|finding)|внешний факт)\s*:", re.I)
PRIVATE = {
    "private key": r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----",
    "token": r"\b(?:gh[pousr]_|github_pat_|glpat-|xox[baprs]-|sk-|[rs]k_live_)[\w-]{10,}"
             r"|\beyJ[\w-]{8,}\.eyJ[\w-]{8,}\.[\w-]{8,}"
             r"|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bBearer\s+[\w./+=-]{8,}",
    "credential": r"""(?:password|passwd|secret|token|api[_-]?key)["']?\s*[:=]\s*["']?[^\s"']{4,}""",
    "private IPv4": r"(?<![\d.])(?:10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|192\.168)"
                    r"(?:\.\d{1,3}){2}(?!\d)",
    "home path": r"/(?:home|Users)/",
}


class StrategyLoader(yaml.SafeLoader):
    """Reject duplicate keys so that one declaration cannot hide another."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value) or not all(isinstance(k, str) for k in mapping):
            raise yaml.YAMLError("Expected unique string keys")
        return mapping


# Preserve ISO date targets as JSON strings even when unquoted in YAML.
StrategyLoader.add_constructor("tag:yaml.org,2002:timestamp", StrategyLoader.construct_scalar)


def load_inputs(folder, errors):
    data = {}
    for name, schema in SCHEMAS.items():
        file = folder / f"{name}.yaml"
        try:
            if file.is_symlink() or not file.is_file():
                raise OSError
            data[name] = yaml.load(file.read_text(encoding="utf-8"), Loader=StrategyLoader)
        except (OSError, UnicodeError, yaml.YAMLError, ValueError, RecursionError):
            errors.append(f"{file.name}: unreadable or invalid YAML, use unique string keys")
            continue
        for error in schema.iter_errors(data[name]):
            # Never print instance values or parser excerpts from a private bundle.
            path = error.json_path
            if error.validator == "required":
                path += "." + error.message.split("'")[1]
            errors.append(f"{file.name} {path}: schema check failed ({error.validator})")
    return data


def is_https(ref):
    try:
        url = urlsplit(ref)
        if url.scheme != "https" or url.username is not None or url.port == 0 or re.search(r"\s", ref):
            return False
        labels = (url.hostname or "").split(".")
        return len(labels) >= 2 and all(
            re.fullmatch(r"[^\W_](?:[\w-]{0,61}[^\W_])?", label) for label in labels
        )
    except ValueError:
        return False


def reference(folder, ref):
    if is_https(ref):
        return True
    path = Path(ref.split("#", 1)[0])
    if path.is_absolute() or ".." in path.parts or not path.suffix:
        return False
    try:
        file = folder / path
        return file.resolve().is_relative_to(folder.resolve()) and file.is_file()
    except (OSError, ValueError, RuntimeError):
        return False


def check_trace(folder, priorities, gaps, errors):
    records = {gap["id"]: gap for gap in gaps}
    if len(records) != len(gaps):
        errors.append("gaps.yaml: duplicate gap ID")
    if len({p["id"] for p in priorities}) != len(priorities):
        errors.append("traceability.yaml: duplicate priority ID")

    used = set()
    for i, p in enumerate(priorities):
        where = f"traceability.yaml priorities[{i}]"
        for j, ref in enumerate(p["source_refs"]):
            if not reference(folder, ref):
                errors.append(f"{where}.source_refs[{j}]: expected HTTPS URL or existing local document")
        if p["target_value"] not in PENDING and not p.get("target_approved_by"):
            errors.append(f"{where}.target_approved_by: required for a concrete target")

        covered = {name: set() for name in [*KINDS.values(), "value_model"]}
        for j, key in enumerate(p["gap_refs"]):
            gap = records.get(key)
            if not gap or gap["priority_id"] != p["id"] or gap["domain"] not in p["domains"]:
                errors.append(f"{where}.gap_refs[{j}]: expected a gap for this priority and domain")
                continue
            covered[gap["missing_artifact_type"]].add(key)
            used.add(key)
        for catalog, kind in KINDS.items():
            links = p["links"][catalog]
            if not links and not covered[kind]:
                errors.append(f"{where}.links.{catalog}: missing link needs a {kind} gap")
            for j, key in enumerate(links):
                if key not in INDEX[catalog] and key not in covered[kind]:
                    errors.append(f"{where}.links.{catalog}[{j}]: unknown ID, use a matching GAP-NNN")
        model = p.get("value_model_ref")
        if model and model.strip():
            if not reference(folder, model):
                errors.append(f"{where}.value_model_ref: invalid model reference")
        elif not covered["value_model"]:
            errors.append(f"{where}.value_model_ref: missing model needs a value_model gap")
    for key in sorted(records.keys() - used):
        errors.append(f"gaps.yaml: {key} missing from its priority's gap_refs")


def check_document(name, body, errors, offset=0):
    cited = False
    for n, line in enumerate(body.splitlines(), offset + 1):
        line = line.strip()
        if not line or (line.startswith("#") and not FACT.search(line)):
            continue
        where = f"{name}:{n}"
        tagged = "[Assumption]" in line or "[Допущение]" in line
        if not tagged and ASSUMPTION.search(line):
            errors.append(f"{where}: add [Assumption] or [Допущение]")
        linked = any(is_https(url) for url in LINK.findall(line))
        cited |= linked
        finding = name == "environment.md" and not tagged and not line.startswith(">")
        if not linked and (FACT.search(line) or finding):
            errors.append(f"{where}: external finding needs a Markdown HTTPS link on this line")
    if name in ("environment.md", "strategy.md") and not cited:
        errors.append(f"{name}: missing Markdown HTTPS source")


def scan_public(folder, suffixes, errors):
    endings = "|".join(re.escape(s.lstrip(".")) for s in ("internal", "local", *suffixes))
    rules = {**PRIVATE, "internal hostname": rf"\b[\w-]+(?:\.[\w-]+)*\.(?:{endings})\b"}
    for path in sorted(folder.rglob("*")):
        name = path.relative_to(folder)
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            errors.append(f"{name}: cannot audit a symlink or special file")
            continue
        if path.is_dir():
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (UnicodeError, OSError):
            errors.append(f"{name}: cannot audit as UTF-8 text")
            continue
        for n, line in enumerate(lines, 1):
            for label, pattern in rules.items():
                if re.search(pattern, line, re.I):
                    errors.append(f"{name}:{n}: possible {label}")


def validate(folder, public=False, suffixes=()):
    errors = []
    data = load_inputs(folder, errors)
    brief = data.get("company-brief")
    if isinstance(brief, dict) and brief.get("public-ok") is True:
        public = True
    if not errors:
        check_trace(folder, data["traceability"]["priorities"], data["gaps"]["gaps"], errors)

    for name in MARKDOWN:
        file = folder / name
        try:
            if file.is_symlink() or not file.is_file():
                raise OSError
            body = file.read_text(encoding="utf-8")
            if not body.strip():
                raise OSError
        except (OSError, UnicodeError):
            errors.append(f"{name}: expected a non-empty UTF-8 document")
            continue
        offset = 0
        if name == "strategy.md" and body.startswith("---\n"):
            try:
                header, sep, rest = body[4:].partition("\n---\n")
                fields = yaml.load(header, Loader=StrategyLoader)
                if not sep or not isinstance(fields, dict) or type(fields.get("public-ok", False)) is not bool:
                    raise yaml.YAMLError
                public |= fields.get("public-ok", False)
                offset = header.count("\n") + 3
                body = rest
            except (yaml.YAMLError, ValueError, RecursionError):
                errors.append("strategy.md: invalid YAML frontmatter or public-ok flag")
        check_document(name, body, errors, offset)
    if public:
        scan_public(folder, suffixes, errors)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--public", action="store_true", help="force a privacy scan of the bundle")
    parser.add_argument("--internal-suffix", action="append", default=[], help="extra private DNS suffix (repeatable)")
    args = parser.parse_args()
    errors = validate(args.directory, args.public, args.internal_suffix)
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("Strategy valid (0 errors)")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
