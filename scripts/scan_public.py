"""Check tracked public materials offline. Report locations without leaking values."""

import re
import subprocess
from pathlib import Path
from xml.etree import ElementTree
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]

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
    "internal hostname": r"\b[\w-]+(?:\.[\w-]+)*\.(?:internal|local|lab|corp|lan)\b",
    "email": r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b",
}
PATTERNS = {name: re.compile(pattern, re.I) for name, pattern in PRIVATE.items()}


def parts(path):
    """Yield the text behind each file, including notes and hyperlink targets."""
    if path.is_symlink():
        raise ValueError("refusing to follow a symlink")
    if path.suffix.lower() == ".pptx":
        with ZipFile(path) as deck:
            for name in deck.namelist():
                if name.endswith((".xml", ".rels")):
                    root = ElementTree.fromstring(deck.read(name))
                    # A single word can span multiple formatting runs.
                    for paragraph in root.iterfind(".//{*}p"):
                        yield name, "".join(paragraph.itertext())
                    yield name, "\n".join(root.itertext())
                    yield name, "\n".join(v for node in root.iter() for v in node.attrib.values())
    elif path.suffix.lower() == ".pdf":
        for command in (["pdftotext", str(path), "-"], ["pdfinfo", str(path)],
                        ["pdfinfo", "-meta", str(path)], ["pdfinfo", "-url", str(path)]):
            text = subprocess.check_output(command, stderr=subprocess.DEVNULL)
            yield command[0], text.decode("utf-8")
    else:
        yield "", path.read_text(encoding="utf-8")


def findings(path):
    for part, text in parts(path):
        for line, value in enumerate(text.splitlines(), 1):
            for label, pattern in PATTERNS.items():
                if pattern.search(value):
                    yield part or str(line), label


def main():
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    failed = False
    for name in filter(None, files):
        try:
            for location, label in sorted(set(findings(ROOT / name))):
                print(f"{name}:{location}: {label}")
                failed = True
        except (OSError, ValueError, BadZipFile, ElementTree.ParseError, subprocess.CalledProcessError):
            print(f"{name}: unable to complete privacy scan")
            failed = True
    if not failed:
        print("No privacy findings in tracked files.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
