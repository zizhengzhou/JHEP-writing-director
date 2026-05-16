# Best-practice paper download policy

This policy applies after candidates in `candidate_inventory.md` have been reviewed and approved for paper-card extraction.

## What may be downloaded

- arXiv source archives from `https://arxiv.org/e-print/<arxiv-id>`
- ar5iv HTML snapshots from `https://ar5iv.labs.arxiv.org/html/<arxiv-id>` when available and useful
- small metadata files created by maintainers

## What should not be downloaded by default

- publisher PDFs
- full publisher HTML
- unrelated supplementary material
- files not needed for writing-pattern extraction

## Local naming

Use a safe directory name under `resources/raw/best_practice_papers/`.

Examples:

- `0709.0293/`
- `0808.1446/`
- `astro-ph_0210603/`
- `hep-ph_0703164/`

## Required metadata

Each approved downloaded candidate should have:

- `metadata.yaml`
- source URL
- access date
- checksum for downloaded files
- note on intended extraction use

## Extraction boundary

Downloaded material is a research resource, not prompt text. Prompt and rubric updates must be based on short, paraphrased, structured paper cards.
