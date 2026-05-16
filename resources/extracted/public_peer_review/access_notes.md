# Public peer-review access notes

The public peer-review source set is lower priority than JHEP official rules and is used only for evaluator behavior.

## Current state

- Some SciPost URLs are challenge-protected and may return an Anubis anti-bot page to non-browser fetches.
- Challenge pages have been stored only as fetch diagnostics and are marked `blocked_by_challenge` in `resources/source_manifest.json`.
- Do not extract evaluator behavior from those challenge pages.
- Keep the source URLs in the inventory so that a browser-assisted refresh can populate the real content later.

## Currently accessible non-blocked source

- `resources/raw/public_peer_review/F1000Research_about.html`

## Safe interpretation

- Public peer-review resources can inform tone, issue framing, and constructive structure.
- They cannot define JHEP compliance.
- They cannot authorize Worker to add scientific content.
