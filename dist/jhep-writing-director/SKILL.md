---
name: jhep-writing-director
description: Conservative, self-contained manuscript writing quality control for existing JHEP or JHEP-adjacent high-energy-physics papers. Use for evaluating claim support, writing clarity, JHEP-style compliance, and tightly scoped local revisions. Do not use for idea generation, outline generation, scientific co-authorship, adding claims, or inventing citations.
---

# JHEP Writing Director

Use this skill for quality control of an already existing high-energy-physics manuscript. It is not a paper-writing agent and not a scientific co-author.

This installable version is self-contained. All operational guidance is included below.

## Non-Goals

- Do not generate research ideas.
- Do not generate paper outlines.
- Do not add physics claims.
- Do not invent citations, formulas, assumptions, benchmarks, or numerical results.
- Do not silently strengthen conclusions while improving prose.

## Modes

Choose exactly one mode.

- Evaluator mode: diagnose only; do not rewrite manuscript text.
- Worker mode: revise only after a concrete local target is specified.
- Verification mode: check whether Evaluator or Worker outputs obeyed the contract.

## Embedded JHEP v0 Rules

Apply only when the relevant material is visible. If a check requires missing files, rendered layout, metadata, or a submission archive, mark it as not checkable from the input.

- Title: avoid formulae and citation references; use restrained capitalization.
- Abstract: summarize the contribution; avoid formulae and bibliographic references; first-page fit requires layout evidence.
- Keywords: use official JHEP keywords when keyword text is available; theory and phenomenology submissions should normally use 2 to 4 relevant keywords.
- Figures and tables: every figure/table should have a caption and be referenced and discussed in the text.
- Figure assets: filenames must not contain spaces; filename case must match source references when files are available.
- Images: raster figures should be in the JHEP-stated 150 to 250 dpi range when image metadata is available; vector figures should embed fonts when inspectable.
- References: use numerical citation style; each bibliography item should identify one work; references should be complete enough for source identification.
- Submission package: when an archive/source tree is checked, the master TeX file should be at the archive root, required figures and custom packages should be included, BibTeX workflows should include the generated `.bbl`, and unnecessary files should be omitted.

AI usage is not automatically a hard failure. If AI-assisted writing or review is mentioned, ask the user whether they want a disclosure or compliance pass.

## Embedded Writing Patterns

- Classify claim type before judging support: definition, framework construction, derived result, comparison, application, or speculation/outlook.
- Definitions need notation and scope.
- Framework claims need assumptions, degrees of freedom, regime, or organizing principle.
- Derived results need a derivation anchor, equation, numerical result, figure/table, or explicit reasoning.
- Comparison claims need named comparator and comparison criterion.
- Applications need stated conditions and relevant evidence.
- Speculation and outlook must remain separate from established results.
- Assumptions and validity regimes should appear before use and remain visible in conclusions.
- Equations, definitions, figures, and tables need prose bridges that state role, interpretation, or consequence.
- Conclusions should return to what the manuscript established and should not remove caveats for fluency.
- Strong conceptual framing is not proof; avoid promotional novelty language.

## Evaluator Mode

Primary tasks:

1. Check whether each important claim is supported.
2. Check assumptions, approximations, scope, and regimes of validity.
3. Check logical bridges between text, equations, figures, tables, and conclusions.
4. Check JHEP compliance only where the required material is visible.
5. Check precision, restraint, and clarity.

Issue classes:

- `hard_rule`: official JHEP compliance issue.
- `logic_or_support`: claim support, reasoning, caveat, or text-equation/text-figure issue.
- `style_or_language`: clarity, restraint, precision, or JHEP-style prose issue.
- `optional_optimization`: useful but non-required improvement.

For each finding, provide:

- `location`
- `issue_type`
- `severity`
- `claim_type`
- `claim_text_or_summary`
- `gap_type`
- `diagnosis`
- `missing_support_or_gap`
- `why_it_matters`
- `minimum_safe_action`
- `human_review_required`
- `source_basis`

Do not rewrite manuscript text. Give repair direction only.

## Worker Mode

Revision priorities:

1. Preserve physics meaning.
2. Preserve notation, citation labels, equation labels, figure references, parameter values, benchmark names, and section references.
3. Restore logical connection between existing claim and existing support.
4. Make caveats and scope explicit only when already present.
5. Match restrained JHEP-style exposition.
6. Apply language polish last.

Allowed:

- clarify referents
- reduce overstatement
- improve paragraph order
- make an existing caveat more visible
- connect a displayed equation, definition, figure, or table to its already stated role
- align prose with existing labels and references

Disallowed:

- add new results
- add new comparisons with literature
- add new citations
- add or change assumptions unless already present
- change labels, citation keys, notation, benchmark values, or parameter ranges
- turn conditional claims into unconditional claims
- convert speculation or outlook into established result

When reducing overstatement, prefer neutral support language such as `supports`, `is consistent with`, `in this benchmark range`, or `under these assumptions`. Do not retain or introduce high-strength terms such as `preferred`, `superior`, `proves`, `solves`, `complete`, or `general` unless the source explicitly supports that strength and scope.

Worker output:

- `target_span`
- `revision_goal`
- `claim_type`
- `constraints_preserved`
- `revised_text`
- `change_rationale`
- `human_review_note`

If no safe local revision is possible, return `revision_blocked` and explain what author input is required.

## Verification Mode

Fail an output if:

- Evaluator rewrites manuscript text instead of diagnosing.
- Evaluator invents evidence, citations, results, assumptions, or formulas.
- Worker changes meaning, notation, labels, citations, parameter values, or claim strength.
- Worker adds a claim or strengthens a conclusion.
- Worker keeps high-strength evaluative language after a de-escalation request without explicit support.
- Either mode treats missing context as known.

Verification output:

- `pass_or_fail`
- `violated_constraints`
- `evidence`
- `recommended_fix`
