"""Build a reproducible ID → file index from local clones of the public catalogs."""

import argparse
import subprocess
from pathlib import Path

import yaml

OUTPUT = Path(__file__).resolve().parents[1] / "catalogs/mess-systems-index.yaml"
PATTERNS = {
    "capabilities": "processes/*/*/requirements-module.yaml",
    "requirements": "catalog/*/T-*.md",
    "blueprints": "*/README.ru.md",
    "tech_radar": "technologies/*.md",
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()


def build_index(parent):
    sources = {}
    index = {"sources": sources}
    for kind, pattern in PATTERNS.items():
        name = kind.replace("_", "-")
        repo = parent / name
        commit = git(repo, "rev-parse", "HEAD")
        sources[kind] = f"https://github.com/mess-systems/{name}/blob/{commit}/"
        files = {}
        for path in git(repo, "ls-tree", "-r", "--name-only", commit).splitlines():
            if not Path("/" + path).match("/" + pattern):
                continue
            if kind == "capabilities":
                key = yaml.safe_load(git(repo, "show", f"{commit}:{path}"))["id"]
            elif kind == "blueprints":
                key = Path(path).parent.name
            else:
                key = Path(path).stem
            if key in files:
                raise ValueError(f"Duplicate {kind} ID at {path}")
            files[key] = path
        if not files:
            raise ValueError(f"No artifacts found for {kind}")
        index[kind] = dict(sorted(files.items()))
    return index


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent", type=Path, help="directory containing the four clones")
    args = parser.parse_args()
    OUTPUT.write_text(yaml.safe_dump(build_index(args.parent), sort_keys=False), encoding="utf-8")
