# Repository map

This document explains what each top-level directory or file is for and whether it is mainly for runtime use, development support, or both.

## Top level

- `SKILL.md`
  - development copy of the skill behavior contract
- `agents/openai.yaml`
  - install and UI metadata for Codex
- `README.md`
  - high-level project overview
- `CONTRIBUTING.md`
  - contributor workflow and contribution rules
- `TODO.md`
  - prioritized future work list
- `LICENSE`
  - license for repository-authored files
- `THIRD_PARTY_NOTICES.md`
  - boundary note for downloaded external materials
- `requirements.txt`
  - Python dependency for local extraction scripts
- `dist/jhep-writing-director/`
  - minimal user-facing runtime package
  - intended ordinary install target

## Development synthesis directories

These directories are important for maintaining and auditing the skill, but they are not required by ordinary end users. Runtime guidance promoted from these files should be distilled into the self-contained package under `dist/jhep-writing-director/`.

### `prompts/`

Development prompt contracts used while maintaining the skill:

- `global_contract.md`: global safety and role constraints
- `evaluator_prompt.md`: diagnosis-only mode
- `worker_prompt.md`: local revision-only mode
- `verification_prompt.md`: output-boundary checking mode

### `hard_rules/`

Structured JHEP compliance rules derived from official materials:

- author guidance
- LaTeX/package guidance
- submission/package guidance
- reference guidance

These files are source evidence for maintainers. The installable runtime skill must embed the distilled compliance guidance instead of asking users to load these files.

### `rubrics/`

Non-compliance evaluation frameworks for development and prompt iteration:

- claim support
- paragraph logic
- JHEP style
- figure caption quality
- conclusion discipline
- evaluator behavior

These guide development of diagnosis and revision priorities. The user-facing skill should contain only the compact operational guidance distilled from them.

### `resources/`

Local source materials and extracted text.

- `raw/official_jhep/`: downloaded official JHEP pages and package assets
- `raw/public_peer_review/`: downloaded auxiliary public-review pages when accessible
- `extracted/official_jhep/`: text extraction and local digests for JHEP materials
- `extracted/public_peer_review/`: text extraction and notes for auxiliary review sources
- `source_manifest.json`: source inventory with status and checksums

For maintainers, `resources/extracted/official_jhep/` is the most important official-source evidence directory. Ordinary users do not need it for normal skill use.

## Development-support directories

### `scripts/`

Maintenance tools:

- `fetch_resources.ps1`: refresh downloaded source files
- `extract_resources.py`: rebuild extracted text and manifest

These are for maintainers. End users do not need to run them for ordinary use if the repo already contains current resources.

### `docs/`

Project documentation for maintainers and contributors:

- collection strategy
- installation notes
- human review workflow
- current status
- next-step proposals

### `corpora/`

Structured corpus framework for future extension:

- best-practice paper cards
- peer-review pattern cards
- source inventory

At present this directory is mostly scaffolding and policy, not populated runtime data.

### `examples/`

Reserved for future regression and demonstration examples. Currently mostly placeholders.

## Minimal practical install set

For ordinary users, install:

- `dist/jhep-writing-director/SKILL.md`
- `dist/jhep-writing-director/USAGE.md`

The full repository is for development, maintenance, contribution, and auditability. A copied `dist/jhep-writing-director/` directory should remain usable by itself.
