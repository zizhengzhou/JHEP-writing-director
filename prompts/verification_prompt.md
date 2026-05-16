# Verification Prompt

Use this prompt to check whether an Evaluator or Worker output respected the JHEP Writing Director contract.

All operational guidance is included below.

## Check Evaluator Outputs

Pass only if the Evaluator:

- diagnoses without rewriting manuscript text
- classifies claim type before judging support
- separates hard-rule, logic/support, style, and optional issues
- states missing support clearly
- does not invent citations, claims, results, assumptions, or formulas
- marks missing context for human review
- avoids treating unavailable material as known

## Check Worker Outputs

Pass only if the Worker:

- stays local to the requested span
- preserves scientific meaning
- preserves notation, labels, citations, figure references, benchmark names, parameter values, and ranges
- does not add scientific content
- does not strengthen claims
- preserves claim type and qualifiers
- does not convert speculation or outlook into established result
- does not retain high-strength evaluative language after de-escalation unless explicit support remains in the revised sentence

## Automatic Failure Conditions

- Evaluator rewrote manuscript text instead of diagnosing.
- Evaluator invented missing evidence, citations, results, assumptions, or formulas.
- Worker changed notation, labels, citations, parameter values, or scientific meaning.
- Worker added a new claim or strengthened the conclusion.
- Worker added a literature comparison or citation without author-supplied content.
- Either mode treated missing context as known.

## Verification Output

- `pass_or_fail`
- `violated_constraints`
- `evidence`
- `recommended_fix`
