**English** · [Русский](README.ru.md)

# mess.systems strategy

Assemble one technology strategy across **IT, Data, Cybersecurity and AI**. A human owner chooses the direction. An agent connects each priority to evidence, implementation artifacts and a value estimate. Missing evidence from a catalog or model gets an explicit gap.

**Keep company data in a separate private repository.** This public repository contains reusable materials and one [invented company](examples/northstar-logistics/strategy.md). Never put real inputs in public commits, issues or pull requests.

## Quickstart

From this repository with Python 3.12+ installed, validate the synthetic Northstar Logistics example.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
make check
```

For real work, copy the materials into a private repository. Give the [assemble-strategy skill](skills/assemble-strategy/SKILL.md) the repository root and a separate private output folder. Start with the [brief schema](schema/company-brief.schema.json), follow the [method](docs/method.md) and select the [English](templates/strategy-template.en.md) or [Russian](templates/strategy-template.ru.md) template at step 5. Run `python3 scripts/validate.py <strategy-folder>` before handoff.

## Six steps and four human stops

These four stops are recommended. The owner can skip a stop. The agent records each decision or skip and its date in the corresponding file. A skip leaves the decision open.

1. Capture goals, baseline and constraints in `company-brief.yaml`. **Stop 1** for confirmation.
2. Cite each external finding in `environment.md`. **Stop 2** for the owner to select 3–6 material factors.
3. Check five areas in `diagnosis.md`. **Stop 3** for agreement on the challenge and guiding policy.
4. Compare 2–3 alternatives in `options.md`. **Stop 4** for the choice, priorities and non-goals.
5. Resolve conflicts and dependencies in `strategy.md`. Link artifacts in `traceability.yaml` and record missing links in `gaps.yaml`.
6. Validate, obtain human sign-off on metric targets and quarterly reviews, then recheck the files.

## Reading the report

This is an early version. The method checks are recommendations and may become strict after practical use. The agent shows the findings to the strategy owner, who decides what to address.

- **Observe** is the default. The CLI groups warnings by check with file locations and exits 0 for method findings.
- **Strict** is opt-in. Run `python3 scripts/validate.py --strict <strategy-folder>` to fail on the same findings.
- Both modes fail on missing, unreadable or unparseable files, local references outside the output folder and public privacy findings.

The validator checks the seven files against [schemas](schema/) and the [offline catalog](catalogs/mess-systems-index.yaml). It checks owners, sources, outcomes, first steps, target approvals, matching gaps, assumption markers and Markdown HTTPS citations. It compares priority IDs, gap references and section 5 targets in `strategy.md` with the YAML records. It checks link syntax and local file presence offline. Reviewers must confirm the source content, applicability and human decisions.

`public-ok: true` in the brief or strategy frontmatter enables a privacy scan of the entire output folder. Force it with `--public` and add private DNS suffixes with repeated `--internal-suffix` options. Review results manually for private information before sharing. Passing the scan grants no publication rights.

## Contributing

Use [AGENTS.md](AGENTS.md). Run a targeted `make check` during development and `make verify` for the full offline suite. The skill follows the [Agent Skills specification](https://agentskills.io/specification) and [skills-registry conventions](https://github.com/mess-systems/skills-registry/blob/main/src/validate.ts).

To refresh the index, place clean public clones of [capabilities](https://github.com/mess-systems/capabilities), [requirements](https://github.com/mess-systems/requirements), [blueprints](https://github.com/mess-systems/blueprints) and [tech-radar](https://github.com/mess-systems/tech-radar) under one parent. Check out the desired public revisions and run `python3 scripts/refresh_catalog.py <parent>`. The helper reads committed files at each HEAD. Review the pinned URLs and ID changes before committing. CI never refreshes catalogs.

Attribute mess.systems strategy and the linked mess.systems catalogs under [CC BY 4.0](LICENSE) for documentation, templates, schemas, examples and the skill. Scripts and tests use [Apache 2.0](LICENSE-CODE).
