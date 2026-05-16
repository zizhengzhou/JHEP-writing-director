# JHEP Writing Director

This repository develops a conservative, auditable AI skill for JHEP manuscript writing quality control. The target is not idea generation, outline design, or co-authorship. The target is constrained review and constrained local revision of an already existing high-energy-physics manuscript. The repository produces a small installable Codex skill package and also keeps the development evidence needed for maintenance and review.

## Project purpose

The skill is intended to help with:

- JHEP compliance checking against official journal rules.
- Writing-quality diagnosis for abstract, introduction, main text, figure captions, conclusion, and references.
- Claim-support checking: whether statements are actually supported by equations, figures, tables, numerical results, citations, or surrounding argument.
- Structured outputs that make later human review faster and more reliable.

## Installation model

This repository now distinguishes between:

- the development repository at the root
- the user-facing installable skill in `dist/jhep-writing-director/`

The installable user version is intentionally small and self-contained. It embeds the current distilled runtime behavior directly in a small number of Markdown files and does not require the user to maintain local resources, rule files, paper cards, prompts, rubrics, or scripts.

## Development repo vs user skill

Use `dist/jhep-writing-director/` for ordinary installation and use. That directory is the user-facing skill.

Use the repository root only for:

- source collection
- rule maintenance
- paper-card extraction
- prompt iteration
- audit trail preservation
- contributor workflow

Runtime prompts must be self-contained. They should embed the distilled rule and writing-pattern guidance directly, rather than instructing the user or agent to read `resources/`, `hard_rules/`, `corpora/`, `rubrics/`, `docs/`, or development prompt files.

## Non-goals

The project must not turn the agent into a scientific co-author. In particular:

- It must not generate new research ideas.
- It must not generate new paper outlines.
- It must not add new physics claims.
- It must not invent citations, formulas, benchmarks, assumptions, or results.
- It must not silently strengthen conclusions during editing.

## Two roles

### Evaluator / referee mode

Evaluator diagnoses only. It does not rewrite prose.

Allowed behavior:

- Flag over-strong or under-qualified claims.
- Flag missing support from equations, figures, tables, numbers, citations, or argument.
- Flag missing assumptions, approximations, caveats, or regimes of validity.
- Flag weak logical bridges between equations, figures, and conclusions.
- Flag likely referee concerns and style mismatches with JHEP.

Disallowed behavior:

- No paragraph rewriting.
- No new idea generation.
- No outline generation.
- No invented scientific content.
- No invented citations.
- No scientific judgment on behalf of the authors when evidence is ambiguous.

### Worker / revision mode

Worker revises only after a target has already been specified by the author or Evaluator.

Allowed behavior:

- Improve clarity, restraint, logical flow, and JHEP-appropriate style.
- Preserve physics meaning, notation, equation labels, citation labels, and figure references.
- Make local edits that reduce ambiguity without changing scientific content.

Disallowed behavior:

- No new physics claims.
- No stronger conclusions than the source text supports.
- No invented citations or literature positioning.
- No changes to research content, results, or scope.
- No acting as a referee.

## Priority of injected materials

1. `Priority 1`: JHEP official rules. These are hard rules for compliance.
2. `Priority 2`: Best-practice JHEP or JHEP-adjacent papers. These provide structured writing patterns only.
3. `Priority 3`: Public peer-review reports. These train evaluator behavior, not compliance logic.
4. `Priority 4`: Internal group preferences. These may shape defaults but never override hard rules.

## Source handling principles

- Every injected item must have a traceable source.
- Official JHEP materials outrank all other materials.
- Extract structured patterns from papers and public reviews; do not store or reuse long copied text.
- Mark uncertainty for human review instead of filling gaps speculatively.
- Separate hard-rule violations, logic/exposition problems, language/style issues, and optional suggestions.
- Treat AI-disclosure questions as a separate user-choice prompt in this project unless a specific compliance pass explicitly asks for them.

## Repository layout

- `dist/jhep-writing-director/`: minimal user-facing runtime skill package.
- `LICENSE`: license for repository-authored files.
- `THIRD_PARTY_NOTICES.md`: boundary note for downloaded external materials.
- `resources/`: local raw source files, extracted text, and resource manifest.
- `scripts/`: refresh and extraction scripts for source resources.
- `SKILL.md`: development copy of the behavior contract.
- `CONTRIBUTING.md`: collaboration rules for contributors to the shared skill repo.
- `prompts/`: development role prompts and verification prompts.
- `rubrics/`: development scoring and diagnostic rubrics.
- `hard_rules/`: development structured summaries of official JHEP rules.
- `corpora/`: structured extraction targets for best-practice papers and public peer review.
- `examples/`: future evaluator and worker output examples.
- `docs/`: collection strategy, human review flow, copyright notes.
- `TODO.md`: prioritized next steps.

See `docs/repository_map.md` for a fuller directory-by-directory explanation.

## What is already done

- Initialized the repository as an installable Codex skill.
- Defined the evaluator, worker, and verification role split.
- Added initial prompt contracts under `prompts/`.
- Added initial rubrics under `rubrics/`.
- Added initial structured JHEP hard rules under `hard_rules/`.
- Downloaded official JHEP source materials into `resources/raw/official_jhep/`.
- Extracted local readable text and a manifest into `resources/extracted/` and `resources/source_manifest.json`.
- Added contributor guidance, licensing, third-party notices, and install notes.

## What is currently usable

The current version is a conservative v0 that can already support:

- JHEP-oriented compliance checking for title, abstract, keywords, references, figure/table handling, and submission-package details when the relevant input files are provided
- evaluator-style diagnosis of claim support, logic bridges, and restrained JHEP-style exposition
- worker-style local revision under strict meaning-preservation constraints
- verification of role-boundary violations and obvious overreach

The user-facing runtime version in `dist/jhep-writing-director/` is self-contained and does not require a populated local corpus or local raw resources for ordinary use.

## What is not finished yet

- best-practice paper cards are still templates, not a populated corpus
- public peer-review pattern cards are still templates, not a populated corpus
- browser-assisted refresh for challenge-protected SciPost pages is not implemented
- example evaluator outputs and worker revisions are not populated yet
- a dedicated verifier script is not implemented yet

## Initial workflow

1. Refresh local official and auxiliary sources into `resources/raw/`.
2. Extract local plain-text resources and resource manifest into `resources/extracted/`.
3. Convert official JHEP materials into structured hard rules.
4. Build evaluator rubrics that check support before style.
5. Build worker constraints that only allow local, meaning-preserving revisions.
6. Collect structured paper cards from good JHEP papers without storing long copied text.
7. Collect public peer-review patterns to improve evaluator diagnostics.
8. Validate outputs against human review and refine rubrics.

## Current state

This initial state contains the project skeleton, initial rule schemas, prompt drafts, rubrics, downloaded official JHEP resources, extracted local text, and a first-pass source manifest.

For a structured status summary, see `docs/current_status.md`.
