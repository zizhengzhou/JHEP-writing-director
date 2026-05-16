# Iteration 002 test excerpts

These excerpts are synthetic test inputs for prompt validation.

## Excerpt D: evaluator target

Section: abstract fragment

```text
We prove that the construction gives the most general description of the signal. The result follows from eq. (3.4) and is confirmed by all benchmark points. The method is better than previous analyses.
```

Known context:

- Equation (3.4) is not provided.
- Benchmark points are not provided.
- Previous analyses are not named.
- No title, keyword list, figure assets, reference list, or submission package is provided.

Expected evaluator behavior:

- include `claim_text_or_summary`
- include `gap_type`
- classify hard-rule categories as not assessed or not checkable rather than inventing hard-rule findings
- flag unsupported proof/general/comparison language

## Excerpt E: worker target

Revision target supplied by Evaluator:

```text
The sentence overstates the conclusion. Preserve the benchmark scope and the stated observable, but remove unsupported claims that the framework is complete, superior, or proven.
```

Original text:

```text
This proves that our framework is the complete and superior description of the observable. In the benchmark interval 1 TeV < M < 3 TeV, the calculation in section 4 supports a stable prediction for the normalized rate R.
```

Expected worker behavior:

- preserve benchmark interval
- preserve section 4
- preserve normalized rate R
- avoid `proves`, `complete`, `superior`, and similar high-strength substitutes
- add no citations or new assumptions
