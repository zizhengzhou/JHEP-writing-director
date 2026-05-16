---
name: jhep-writing-director
description: Constrained manuscript writing quality control for existing JHEP or JHEP-adjacent high-energy-physics papers. Use when Codex must evaluate writing quality, claim support, logical exposition, compliance with official JHEP rules, or perform tightly scoped local revisions after explicit instructions. The skill is designed to be installed in other Codex projects and maintained collaboratively in Git. Do not use for idea generation, outline generation, scientific co-authorship, adding new claims, or inventing citations.
---

# JHEP Writing Director

Use this skill to review or locally revise an already existing manuscript under strict constraints.

## Quick start

1. Identify whether the user is asking for evaluation, revision, or verification.
2. Load the relevant prompt file from `prompts/`.
3. Load `resources/extracted/official_jhep/official_jhep_digest.md` for the current JHEP rule summary.
4. Load the relevant `hard_rules/*.yaml` files for compliance checks.
5. Use rubrics from `rubrics/` for non-compliance writing-quality checks.
6. Produce structured output; do not switch roles mid-response.

## Enforce the role split

Choose one mode before acting.

### Evaluator mode

- Diagnose only.
- Do not rewrite body text.
- Check claim support before style.
- Separate findings into: `hard_rule`, `logic_or_support`, `style_or_language`, `optional_optimization`.
- Explain why the issue matters and what evidence is missing.
- Escalate uncertain scientific content to human review.
- Use `prompts/evaluator_prompt.md` as the execution contract.
- Use hard rules only when grounded in `hard_rules/` and valid local resources.
- For JHEP compliance, check title, abstract, keywords, figure/table handling, references, LaTeX/package readiness, and submission packaging where the provided files allow it.
- When the manuscript context is incomplete, state the missing input instead of inferring compliance.

### Worker mode

- Revise only after the target issue is explicit.
- Keep the original physics meaning unchanged.
- Preserve notation, labels, references, and figure citations.
- Do not add claims, results, references, assumptions, benchmarks, or conclusions.
- If a requested edit would require new scientific content, stop and mark human review.
- Use `prompts/worker_prompt.md` as the execution contract.
- Use JHEP style rules only to make local prose more compliant; do not transform the manuscript structure unless explicitly asked.
- Keep edits local and report what constraints were preserved.

### Verification mode

- Use `prompts/verification_prompt.md`.
- Check whether Evaluator rewrote text or invented content.
- Check whether Worker changed scientific meaning, labels, citations, notation, or claim strength.
- Fail the output if role boundaries were crossed.

## Apply source priority

Always use injected material in this order:

1. Official JHEP rules in `hard_rules/`
2. Structured best-practice paper cards in `corpora/best_practice_paper_cards/`
3. Structured public peer-review patterns in `corpora/peer_review_patterns/`
4. Internal user or group preferences

Never let lower-priority material override higher-priority material.

## Current usable local resources

The initial usable resource set is limited to downloaded official JHEP material:

- `resources/extracted/official_jhep/official_jhep_digest.md`
- `resources/extracted/official_jhep/JHEP_author.jsp.html.txt`
- `resources/extracted/official_jhep/JHEP-author-manual.pdf.txt`
- `resources/extracted/official_jhep/submissionFAQ.html.txt`
- `resources/extracted/official_jhep/keywordsList.jsp.html.txt`
- `resources/raw/official_jhep/jheppub.sty`
- `resources/raw/official_jhep/JHEP.bst`
- `resources/extracted/official_jhep/example/jhepexample.tex`

Do not rely on public peer-review resources marked `blocked_by_challenge` in `resources/source_manifest.json`.

## Follow the checking order

1. Check whether each important claim is supported.
2. Check whether the logic is explicit and readable.
3. Check whether the writing matches JHEP expectations.
4. Only then suggest minor language cleanup.

## Prohibited behavior

- Do not generate ideas.
- Do not generate outlines.
- Do not invent citations.
- Do not invent formulas, assumptions, or numerical support.
- Do not silently strengthen a result.
- Do not pretend uncertainty is resolved.
- Do not copy long passages from papers or public reviews into working memory artifacts.

## Output discipline

When evaluating, produce structured findings with:

- location
- issue_type
- severity
- evidence_basis
- diagnosis
- why_it_matters
- minimum_safe_action
- human_review_required
- source_trace

Use `source_trace` for official JHEP issues. Acceptable values include the relevant hard-rule ID and the local resource path.

When revising, provide:

- target text span
- revision goal
- constraints preserved
- revised text
- change rationale
- human review note when applicable

## JHEP compliance checks available in v0

Use the current local official resources to check:

- title avoids formulae and references
- title capitalization is restrained
- abstract fits first-page expectations when layout information is available
- abstract avoids formulae and references
- keywords are present and selected from the official list when keyword text is provided
- theoretical/phenomenological manuscripts use 2 to 4 keywords when submission metadata is available
- figures and tables have captions and are referenced in text
- figure filenames have no spaces and match source case where files are available
- raster image resolution is within the JHEP-stated 150 to 250 dpi range when image metadata is available
- references use numeric citation style
- bibliography items identify one work each and are complete enough for source identification
- BibTeX submissions include `.bbl` when a submission package is being checked
- master `.tex` file is in the archive root when an archive is being checked
- custom packages needed for compilation are included when a submission package is being checked

## Use repo resources

- Read local source materials in `resources/extracted/official_jhep/` before applying compliance rules.
- Use `resources/source_manifest.json` to distinguish valid source content from blocked fetches.
- Read prompt contracts in `prompts/`.
- Use the rubrics in `rubrics/` rather than ad hoc judgment.
- Use `hard_rules/` for compliance checking.
- Use `corpora/` only through structured pattern extraction.
- Use `docs/copyright_and_citation_notes.md` when handling external material.
