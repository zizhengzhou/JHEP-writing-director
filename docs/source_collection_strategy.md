# Source collection strategy

## Material classes

### Class 1: JHEP official rules

- Collect only official JHEP help pages, manuals, package pages, and directly linked official assets.
- Normalize each rule into YAML with source URL, status, check target, and violation output.
- Treat these as hard rules.

### Class 2: Best-practice paper corpus

- Select papers using `corpora/corpus_selection_criteria.md`.
- Convert each paper into a structured card.
- Extract patterns, not reusable prose.

### Class 3: Public peer review

- Prefer physics-near open review sources such as SciPost.
- Extract evaluator behavior patterns only.
- Mark domain distance when using non-HEP sources such as F1000Research.

## Injection discipline

1. Inject only the minimum sources needed for the current task.
2. Keep source provenance attached to each rule or pattern.
3. Never let peer-review habits override official JHEP rules.
4. Route any uncertainty or missing science to human review.

## Local resource workflow

1. Fetch raw sources into `resources/raw/` with `scripts/fetch_resources.ps1`.
2. Generate extracted text and `resources/source_manifest.json` with `scripts/extract_resources.py`.
3. Use only sources marked `ok` in the manifest for content extraction.
4. Treat any `blocked_by_challenge` page as a retrieval issue, not as a usable source text.
