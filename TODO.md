# TODO

## P0

- Choose an explicit open-source license before inviting outside contributions.
- Convert the initial `hard_rules/*.yaml` skeletons into a fuller official-rule set with exact source spans and normalized check IDs.
- Decide the canonical output schema for evaluator findings and worker revisions.
- Add a machine-readable severity taxonomy shared by prompts and rubrics.
- Define how manuscript sections and span locations will be referenced across LaTeX source and rendered PDF review.
- Finalize the project policy for AI-disclosure handling as a user-choice prompt rather than a hard failure in this repo.
- Review and extend the initial skill against a few real manuscript excerpts after the current resource-backed draft is stable.
- Run the self-contained runtime check before each release and before accepting prompt changes.

## P1

- Curate the first batch of best-practice JHEP paper cards across particle physics, field theory, and cosmology, with adjacent subareas where useful.
- Curate the first batch of structured peer-review pattern cards, prioritizing SciPost and clearly marking non-JHEP sources.
- Add a verifier pipeline that checks whether worker output changed scientific meaning or references.
- Draft evaluation fixtures and gold-standard examples for unsupported-claim detection.
- Decide whether the distributable `dist/jhep-writing-director/` package should include optional `agents/openai.yaml` metadata or remain Markdown-only.
- Add a browser-assisted resource refresh path for SciPost pages that are blocked by command-line fetch.
- Document the initial resource-backed skill workflow in a short usage note for contributors.

## P2

- Add script support for copying or validating the distributable Codex skill directory once the contracts stabilize.
- Add script support for source-card validation, source-inventory normalization, and rubric linting.
- Define internal preference overlays that can be applied without overriding hard rules.
- Add versioning policy for rules, corpora, prompts, and example outputs.

## P3

- Forward-test the skill on anonymized manuscript excerpts.
- Add regression cases for failure modes such as tone inflation, unsupported hedge removal, and accidental claim strengthening.
- Decide whether to separate pure compliance checking from deeper exposition review in different prompt entry points.
