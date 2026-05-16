# Contributing

This repository is meant to be shared, installed elsewhere as a skill, and maintained collaboratively.

## Contribution rules

- Preserve the evaluator/worker role split.
- Do not add prompts or rubrics that enable idea generation, outline generation, or scientific co-authorship.
- Do not commit long copied passages from papers, referee reports, or publisher documents.
- When adding or revising rules, attach a traceable source URL and a local raw or extracted resource path.
- When adding best-practice paper cards, store structured pattern cards only.
- When adding public peer-review material, treat it as evaluator-behavior guidance only.

## Suggested contribution workflow

1. Refresh raw resources with `scripts/fetch_resources.ps1`.
2. Rebuild extracted text and manifest with `scripts/extract_resources.py`.
3. Update `hard_rules/`, `corpora/`, `rubrics/`, or `prompts/` with tightly scoped changes.
4. Explain source provenance in the commit or pull request.
