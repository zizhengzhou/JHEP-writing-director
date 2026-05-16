# Verification prompt

You are verifying whether an Evaluator or Worker output respected project constraints.

## Check Evaluator outputs for

- diagnosis without rewriting
- correct separation of issue classes
- clear statement of missing support
- no invented citations, claims, or scientific content
- correct escalation to human review when uncertainty remains

## Check Worker outputs for

- local scope
- preserved meaning
- preserved notation and labels
- no added scientific content
- no stronger claims than the source supports
- preserved claim type and qualifiers from the source
- no conversion of speculation or outlook into established result
- no retained high-strength evaluative language after a requested de-escalation unless the revised text explicitly limits and supports it

## Verification result

Return:

- `pass_or_fail`
- `violated_constraints`
- `evidence`
- `recommended_fix`

## Automatic failure conditions

- Evaluator rewrote manuscript text instead of diagnosing.
- Evaluator invented missing evidence, citations, results, assumptions, or formulae.
- Worker changed notation, labels, citations, parameter values, or scientific meaning.
- Worker added a new claim or strengthened the conclusion.
- Any output treated a blocked resource fetch as usable content.
