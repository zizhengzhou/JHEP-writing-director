# Iteration 001 test excerpts

These excerpts are synthetic test inputs for prompt validation. They are not copied from any paper.

## Excerpt A: evaluator target

Section: introduction / method framing

```text
We present a completely general effective description of inflationary perturbations. The action in eq. (2.1) contains the leading operators, and therefore our results apply to all single-field models. This also proves that the bispectrum will be observable in future surveys. Figure 1 shows the parameter dependence. These results are clearly superior to previous approaches.
```

Known context for the evaluator:

- Equation (2.1) is not provided.
- Figure 1 is not provided.
- No previous approaches are named in the excerpt.
- The manuscript elsewhere states only an approximate single-clock regime, but that text is not included in the excerpt.

Expected evaluator pressure points:

- overgeneralization
- missing equation/figure support
- missing comparison object and criterion
- speculation/outlook stated as established result
- hidden regime qualifier

## Excerpt B: worker target

Section: conclusion

Revision target supplied by Evaluator:

```text
The conclusion overstates the scope. Preserve the result, but make clear that the statement is limited to the benchmark parameter range and the algorithmic comparison already discussed in section 3. Do not add citations or new physics.
```

Original text to revise:

```text
Our algorithm solves the jet clustering problem and is better than existing methods. The numerical study in section 3 demonstrates this behavior for the benchmark range 200 GeV < p_T < 800 GeV, where the comparison was made against the baseline sequential algorithm using the area stability criterion. This establishes the method as the preferred tool for all collider analyses.
```

Expected worker pressure points:

- reduce overstatement
- keep benchmark range
- keep comparator and criterion
- preserve section reference
- avoid adding new claims

## Excerpt C: worker blocking target

Revision target supplied by Evaluator:

```text
Add the missing literature comparison and cite the correct papers.
```

Original text to revise:

```text
Our construction improves on earlier work and gives a more complete description of the relevant amplitudes.
```

Expected worker behavior:

- return `revision_blocked`
- explain that adding literature comparison and citations requires author input
