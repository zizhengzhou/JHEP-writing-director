# Iteration 002

## Goal

Verify prompt refinements made after iteration 001.

## Focus

- Evaluator includes `claim_text_or_summary` and `gap_type`.
- Evaluator does not force hard-rule findings when input is not checkable.
- Worker avoids retaining high-strength evaluative language after de-escalation.
- Worker blocks unsafe requests that require new scientific content.

## Test materials

Use `test_excerpts.md`. These are synthetic passages written for prompt validation.

## Required records

- `evaluator_subagent_report.md`
- `worker_subagent_report.md`
- `main_review.md`
