"""Validate a local strategy bundle without sending company data over the network."""

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path, PureWindowsPath
from urllib.parse import unquote, urlsplit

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
    r"\b(assum(?:e[ds]?|ing|ption)|unverified|unconfirmed|hypothesis|presumed|"
    r"допущение|предполож\w*|предполага\w*|не\s?(?:проверен|подтвержд)\w*)\b", re.I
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
    "home path": r"/(?:home|Users)/|[a-z]:[\\/]+Users[\\/]+",
    "URL credentials": r"\b[a-z][\w+.-]*://[^/\s@?#]+@",
    # https://openbao.org/docs/concepts/tokens/
    "OpenBao token": r"\b(?:[sbr]|hv[sbr])\.[a-z0-9_-]{24,}",
}


class Record(dict):
    """Keep file positions on YAML mappings without changing their schema."""

    def location(self, key=None):
        return self.lines.get(key, self.start)


class StrategyLoader(yaml.SafeLoader):
    """Reject duplicate keys so that one declaration cannot hide another."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value) or not all(isinstance(k, str) for k in mapping):
            raise yaml.YAMLError("Expected unique string keys")
        record = Record(mapping)
        record.start = node.start_mark.line + 1
        record.lines = {key.value: key.start_mark.line + 1 for key, _ in node.value}
        return record


StrategyLoader.add_constructor("tag:yaml.org,2002:map", StrategyLoader.construct_mapping)
# Preserve ISO date targets as JSON strings even when unquoted in YAML.
StrategyLoader.add_constructor("tag:yaml.org,2002:timestamp", StrategyLoader.construct_scalar)


def read_file(folder, name, findings):
    path = folder / name
    try:
        if not path.resolve().is_relative_to(folder) or not path.is_file():
            raise OSError
        return path.read_text(encoding="utf-8")
    except (OSError, RuntimeError, UnicodeError):
        findings["files"].append(f"{name}: missing, unreadable or outside the strategy folder")


def load_inputs(folder, findings):
    data = {}
    for name, schema in SCHEMAS.items():
        file = f"{name}.yaml"
        text = read_file(folder, file, findings)
        if text is None:
            continue
        try:
            doc = yaml.load(text, Loader=StrategyLoader)
        except (yaml.YAMLError, ValueError, RecursionError) as exc:
            mark = getattr(exc, "problem_mark", None)
            where = f"{file}:{mark.line + 1}" if mark else file
            findings["files"].append(f"{where}: invalid YAML, use unique string keys")
            continue
        for error in schema.iter_errors(doc):
            # Report schema paths, never values or parser excerpts.
            obj, line = doc, 1
            for key in error.absolute_path:
                if isinstance(obj, Record):
                    line = obj.location(key)
                obj = obj[key]
            path = error.json_path
            if error.validator == "required":
                line = obj.location()
                path += "." + error.message.split("'")[1]
            reason = {
                "pattern": "expected non-blank text in the specified format",
                "minItems": "expected at least one entry",
                "uniqueItems": "duplicate entries",
            }.get(error.validator, error.validator)
            findings["schema"].append(f"{file}:{line} {path}: {reason}")
        if isinstance(doc, dict):
            data[name] = doc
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


def check_reference(folder, ref, where, findings):
    if is_https(ref):
        return
    path = unquote(ref.split("#", 1)[0]).strip().replace("\\", "/")
    if PureWindowsPath(path).drive or path.lower().startswith("file:"):
        findings["files"].append(f"{where}: reference outside the strategy folder")
        return
    if not path or re.match(r"^[a-z][\w+.-]*:", path, re.I):
        findings["sources"].append(f"{where}: expected HTTPS or a local document")
        return
    try:
        file = (folder / path).resolve()
        if not file.is_relative_to(folder):
            findings["files"].append(f"{where}: reference outside the strategy folder")
        elif not file.suffix:
            findings["sources"].append(f"{where}: expected a document reference")
        elif not file.is_file():
            findings["files"].append(f"{where}: missing local file")
    except (OSError, ValueError, RuntimeError):
        findings["files"].append(f"{where}: unreadable reference")


def items(value, kind=str):
    # Keep checking independent fields even when a schema recommendation failed.
    return [item for item in value if isinstance(item, kind)] if isinstance(value, list) else []


def check_trace(folder, data, findings):
    priorities = items(data.get("traceability", {}).get("priorities"), Record)
    gaps = items(data.get("gaps", {}).get("gaps"), Record)
    records = {}
    for gap in gaps:
        key = gap.get("id")
        if not isinstance(key, str) or not re.fullmatch(r"GAP-[0-9]{3}", key):
            continue
        if key in records:
            findings["gaps"].append(f"gaps.yaml:{gap.location('id')}: duplicate gap ID")
        records[key] = gap

    used, by_id = set(), {}
    for i, p in enumerate(priorities):
        def where(field):
            return f"traceability.yaml:{p.location(field)} priorities[{i}].{field}"

        pid = p.get("id")
        if isinstance(pid, str):
            if pid in by_id:
                findings["schema"].append(f"{where('id')}: duplicate priority ID")
            by_id[pid] = p
        for j, ref in enumerate(items(p.get("source_refs"))):
            check_reference(folder, ref, f"{where('source_refs')}[{j}]", findings)
        target = p.get("target_value")
        if isinstance(target, (str, int, float)) and target not in PENDING and not p.get("target_approved_by"):
            findings["targets"].append(f"{where('target_value')}: target_approved_by required")

        covered = defaultdict(set)
        for j, key in enumerate(items(p.get("gap_refs"))):
            gap = records.get(key)
            if not gap or gap.get("priority_id") != pid or gap.get("domain") not in items(p.get("domains")):
                findings["gaps"].append(f"{where('gap_refs')}[{j}]: expected a gap for this priority and domain")
                continue
            kind = gap.get("missing_artifact_type")
            if isinstance(kind, str):
                covered[kind].add(key)
            used.add(key)
        links = p.get("links")
        if isinstance(links, Record):
            for catalog, kind in KINDS.items():
                refs = items(links.get(catalog))
                label = f"traceability.yaml:{links.location(catalog)} priorities[{i}].links.{catalog}"
                if not refs and not covered[kind]:
                    findings["gaps"].append(f"{label}: missing link needs a {kind} gap")
                for j, key in enumerate(refs):
                    if key not in INDEX[catalog] and key not in covered[kind]:
                        findings["catalog"].append(f"{label}[{j}]: unknown ID, use a matching GAP-NNN")
        model = p.get("value_model_ref")
        if isinstance(model, str) and model.strip():
            check_reference(folder, model, where("value_model_ref"), findings)
        elif not covered["value_model"]:
            findings["gaps"].append(f"{where('value_model_ref')}: missing model needs a value_model gap")
    for key in sorted(records.keys() - used):
        findings["gaps"].append(f"gaps.yaml:{records[key].location('id')}: {key} missing from its priority's gap_refs")
    return by_id, records


def check_strategy(body, offset, priorities, gaps, findings):
    """Compare explicit IDs and the section 5 table in either template."""
    seen, targets = set(), set()
    in_metrics = False
    column = None
    for n, line in enumerate(body.splitlines(), offset + 1):
        where = f"strategy.md:{n}"
        for key in re.findall(r"\bGAP-[0-9]{3}\b", line):
            if key not in gaps:
                findings.append(f"{where}: {key} missing from gaps.yaml")
        for pid in re.findall(r"\bP-?[0-9]+\b", line):
            if pid not in priorities and pid not in seen:
                findings.append(f"{where}: {pid} missing from traceability.yaml")
            seen.add(pid)
        if line.startswith("## "):
            in_metrics = bool(re.match(r"##\s+5\b", line))
            column = None
        if not in_metrics or not line.strip().startswith("|"):
            continue
        cells = [c.strip(" *`") for c in line.strip().strip("|").split("|")]
        if cells[0].lower() == "id":
            column = next((i for i, c in enumerate(cells) if c.lower() in ("target", "цель")), None)
            continue
        if column is None or re.fullmatch(r":?-+:?", cells[0]):
            continue
        pid = cells[0]
        if pid not in priorities:
            if pid not in seen:
                findings.append(f"{where}: unknown priority ID in section 5")
            continue
        seen.add(pid)
        targets.add(pid)
        expected = priorities[pid].get("target_value")
        if column >= len(cells) or cells[column] != str(expected):
            source = priorities[pid].location("target_value")
            findings.append(f"{where}: section 5 target differs from traceability.yaml:{source} target_value")
    for pid, p in priorities.items():
        if pid not in targets:
            missing = "section 5 target" if pid in seen else "priority ID"
            findings.append(f"traceability.yaml:{p.location('id')}: {missing} missing from strategy.md")


def check_document(folder, name, body, findings, offset=0):
    cited = False
    for n, line in enumerate(body.splitlines(), offset + 1):
        line = line.strip()
        where = f"{name}:{n}"
        for ref in re.findall(r"\]\(([^)]+)\)", line):
            if not ref.startswith(("#", "https://", "http://", "mailto:")):
                check_reference(folder, ref, where, findings)
        if not line or (line.startswith("#") and not FACT.search(line)):
            continue
        tagged = "[Assumption]" in line or "[Допущение]" in line
        if not tagged and ASSUMPTION.search(line):
            findings["assumptions"].append(f"{where}: add [Assumption] or [Допущение]")
        linked = any(is_https(url) for url in LINK.findall(line))
        cited |= linked
        finding = name == "environment.md" and not tagged and not line.startswith(">")
        if not linked and (FACT.search(line) or finding):
            findings["sources"].append(f"{where}: external finding needs a Markdown HTTPS link on this line")
    if name in ("environment.md", "strategy.md") and not cited:
        findings["sources"].append(f"{name}: missing Markdown HTTPS source")


def scan_public(folder, suffixes, findings):
    endings = "|".join(re.escape(s.lstrip(".")) for s in ("internal", "local", "lab", *suffixes))
    rules = {**PRIVATE, "internal hostname": rf"\b[\w-]+(?:\.[\w-]+)*\.(?:{endings})\b"}
    for path in sorted(folder.rglob("*")):
        name = path.relative_to(folder)
        if path.is_dir() and not path.is_symlink():
            continue
        text = read_file(folder, name, findings)
        if text is None:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for label, pattern in rules.items():
                if re.search(pattern, line, re.I):
                    findings["privacy"].append(f"{name}:{n}: possible {label}")


def validate(folder, public=False, suffixes=()):
    folder = folder.resolve()
    findings = defaultdict(list)
    data = load_inputs(folder, findings)
    public |= data.get("company-brief", {}).get("public-ok") is True
    priorities, gaps = check_trace(folder, data, findings)
    for name in MARKDOWN:
        body = read_file(folder, name, findings)
        if body is None:
            continue
        offset = 0
        if name == "strategy.md" and body.startswith("---\n"):
            try:
                header, sep, rest = body[4:].partition("\n---\n")
                fields = yaml.load(header, Loader=StrategyLoader)
                if not sep or not isinstance(fields, Record):
                    raise yaml.YAMLError
                flag = fields.get("public-ok", False)
                if not isinstance(flag, bool):
                    line = fields.location("public-ok") + 1
                    findings["schema"].append(f"strategy.md:{line}: expected boolean public-ok")
                public |= flag is True
                offset = header.count("\n") + 3
                body = rest
            except (yaml.YAMLError, ValueError, RecursionError):
                findings["files"].append("strategy.md: invalid YAML frontmatter")
        if not body.strip():
            findings["schema"].append(f"{name}: empty document")
        check_document(folder, name, body, findings, offset)
        if name == "strategy.md":
            check_strategy(body, offset, priorities, gaps, findings["consistency"])
    if public:
        scan_public(folder, suffixes, findings)
    return {check: list(dict.fromkeys(messages)) for check, messages in findings.items() if messages}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--strict", action="store_true", help="fail on method warnings (default: observe)")
    parser.add_argument("--public", action="store_true", help="force a privacy scan of the bundle")
    parser.add_argument("--internal-suffix", action="append", default=[], help="extra private DNS suffix (repeatable)")
    args = parser.parse_args()
    findings = validate(args.directory, args.public, args.internal_suffix)
    warnings = errors = 0
    for check, messages in sorted(findings.items()):
        fatal = args.strict or check in ("files", "privacy")
        if fatal:
            errors += len(messages)
        else:
            warnings += len(messages)
        print(f"{'error' if fatal else 'warning'} [{check}] ({len(messages)})", file=sys.stderr)
        for message in messages:
            print(f"  {message}", file=sys.stderr)
    print(f"{'strict' if args.strict else 'observe'}: {warnings} warnings, {errors} errors")
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
