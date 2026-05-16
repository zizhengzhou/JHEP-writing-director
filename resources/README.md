# Resources

This directory stores local source materials and extracted text used by the skill.

## Layout

- `raw/official_jhep/`: downloaded official JHEP pages and package assets.
- `raw/public_peer_review/`: downloaded public peer-review related pages when accessible.
- `extracted/official_jhep/`: plain-text extraction and local notes derived from official JHEP sources.
- `extracted/public_peer_review/`: plain-text extraction and local notes for evaluator-behavior sources.
- `source_manifest.json`: file-level inventory with URL, checksum, size, status, and extracted text path.

## Usage rules

- Treat `raw/official_jhep/` as the source of truth for compliance extraction.
- Treat `raw/public_peer_review/` as auxiliary evaluator-behavior material only.
- Ignore any file marked `blocked_by_challenge` in `source_manifest.json` when extracting content.
- Do not commit large copied excerpts from papers or reviews; commit structured summaries and local notes instead.
- Treat all downloaded third-party materials here as remaining under their upstream terms; see `THIRD_PARTY_NOTICES.md`.
