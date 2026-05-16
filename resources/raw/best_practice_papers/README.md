# Best-practice paper raw resources

This directory is reserved for arXiv source archives, HTML snapshots, or metadata files for selected best-practice paper candidates.

## Current status

No full papers, source archives, PDFs, or HTML snapshots have been downloaded for the initial candidate inventory. The 2026-05-16 research pass checked arXiv abstract pages, arXiv source endpoints, and ar5iv HTML endpoints by URL/HEAD request only.

## Rules

- Store source files only when needed for structured pattern extraction.
- Do not store long copied passages in prompt or rubric files.
- Prefer metadata and structured cards over full-text reuse.
- Keep each paper in its own subdirectory named by arXiv ID, for example `1706.03762/`.
- Record original URLs and access dates in `corpora/best_practice_paper_cards/candidate_inventory.md`.

## Suggested per-paper layout

```text
resources/raw/best_practice_papers/<arxiv-id>/
  source.tar.gz
  html.html
  metadata.yaml
```

Only include files that are actually available and useful.

## Initial candidate endpoints

The current candidate list is recorded in `corpora/best_practice_paper_cards/candidate_inventory.md`. If a candidate is approved for extraction, use these source endpoint patterns:

- arXiv abstract page: `https://arxiv.org/abs/<arxiv-id>`
- arXiv source archive: `https://arxiv.org/e-print/<arxiv-id>`
- ar5iv HTML page: `https://ar5iv.labs.arxiv.org/html/<arxiv-id>`

For legacy arXiv IDs that contain slashes, keep the slash in URLs and replace it with a safe directory name when creating local folders, for example `astro-ph_0210603/`.
