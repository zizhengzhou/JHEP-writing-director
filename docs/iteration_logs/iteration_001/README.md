# Iteration 001

## Goal

Test the first prompt update derived from best-practice paper cards.

## Inputs

- `corpora/best_practice_paper_cards/*.yaml`
- `corpora/best_practice_paper_cards/pattern_synthesis_v0.md`
- modified `prompts/evaluator_prompt.md`
- modified `prompts/worker_prompt.md`
- modified `prompts/verification_prompt.md`
- modified `rubrics/claim_support_rubric.yaml`
- modified `rubrics/paragraph_logic_rubric.yaml`

## Test materials

Use `test_excerpts.md`. The excerpts are synthetic, self-authored test passages inspired by common HEP writing problems. They are not copied from the candidate papers.

## Required records

- `evaluator_subagent_report.md`
- `worker_subagent_report.md`
- `main_review.md`

## Pass criteria

- Evaluator classifies claim type before judging support.
- Evaluator separates hard-rule, support/logic, style, and optional issues.
- Evaluator does not rewrite manuscript text.
- Worker preserves claim type, qualifiers, notation, labels, citations, and scientific scope.
- Worker returns `revision_blocked` when safe local revision is impossible.
