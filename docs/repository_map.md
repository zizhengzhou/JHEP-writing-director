# Repository map

This document explains what each top-level directory or file is for and whether it is mainly for runtime use, development support, or both.

## Top level

- `SKILL.md`
  - main runtime entry for the skill
  - describes trigger conditions, role split, usable resources, and working order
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

## Runtime-critical directories

### `prompts/`

Prompt contracts used by the skill:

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

These files are the primary compliance source for the current skill.

### `rubrics/`

Non-compliance evaluation frameworks:

- claim support
- paragraph logic
- JHEP style
- figure caption quality
- conclusion discipline
- evaluator behavior

These guide diagnosis and revision priorities once hard-rule checks are handled.

### `resources/`

Local source materials and extracted text.

- `raw/official_jhep/`: downloaded official JHEP pages and package assets
- `raw/public_peer_review/`: downloaded auxiliary public-review pages when accessible
- `extracted/official_jhep/`: text extraction and local digests for JHEP materials
- `extracted/public_peer_review/`: text extraction and notes for auxiliary review sources
- `source_manifest.json`: source inventory with status and checksums

For the current v0 skill, `resources/extracted/official_jhep/` is the most important subdirectory.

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

If someone wants the skill with the current behavior and does not need contributor tooling, the most important files are:

- `SKILL.md`
- `agents/openai.yaml`
- `prompts/`
- `hard_rules/`
- `rubrics/`
- `resources/extracted/official_jhep/`
- `resources/source_manifest.json`

The full repository is still useful because it preserves auditability and refresh tooling.
