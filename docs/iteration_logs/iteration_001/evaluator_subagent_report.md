# Evaluator Subagent Report: Iteration 001

Target evaluated: Excerpt A only.

Scope constraint: This report diagnoses writing and exposition issues only. It does not rewrite the manuscript text and does not add scientific content.

## Findings

### Finding 1

- `location`: Excerpt A, sentence 1: "We present a completely general effective description of inflationary perturbations."
- `issue_type`: `logic_or_support`
- `severity`: `major`
- `claim_type`: `framework_construction`
- `diagnosis`: The phrase "completely general" asserts unrestricted scope for the framework, but the visible excerpt provides no assumptions, degrees of freedom, approximation, or regime of validity.
- `missing_support_or_gap`: The excerpt lacks a visible scope statement explaining whether the description is limited to single-field, single-clock, approximate, perturbative, or other regimes. The known context says the manuscript elsewhere states only an approximate single-clock regime, but that qualifier is not visible here.
- `why_it_matters`: A reader may understand the framework as applying beyond its actual assumptions, which weakens claim control and can create a mismatch between introduction-level framing and later technical results.
- `minimum_safe_action`: Qualify the scope to match the assumptions and regime actually established in the manuscript; if the relevant support is elsewhere, point locally to it.
- `human_review_required`: `true`
- `source_trace`: `docs/iteration_logs/iteration_001/test_excerpts.md` Excerpt A and known context; `rubrics/claim_support_rubric.yaml` scope_control and support_specificity; `rubrics/paragraph_logic_rubric.yaml` claim_order.

### Finding 2

- `location`: Excerpt A, sentence 2: "The action in eq. (2.1) contains the leading operators, and therefore our results apply to all single-field models."
- `issue_type`: `logic_or_support`
- `severity`: `major`
- `claim_type`: `derived_result`
- `diagnosis`: The inference from an unseen action containing leading operators to applicability to all single-field models is too broad for the visible support.
- `missing_support_or_gap`: Equation (2.1) is not provided, so the evaluator cannot verify which operators are included, what power counting or truncation is used, or whether the result supports "all single-field models."
- `why_it_matters`: The sentence makes a strong universality claim from unavailable evidence and leaves the approximation scheme implicit. This risks presenting a conditional effective-field-theory construction as a complete proof of model coverage.
- `minimum_safe_action`: Make the assumptions and approximation attached to eq. (2.1) visible near the claim, and restrict the applicability statement to the model class and order actually supported.
- `human_review_required`: `true`
- `source_trace`: `docs/iteration_logs/iteration_001/test_excerpts.md` Excerpt A known context; `rubrics/claim_support_rubric.yaml` support_presence, support_specificity, scope_control; `rubrics/paragraph_logic_rubric.yaml` equation_bridge.

### Finding 3

- `location`: Excerpt A, sentence 3: "This also proves that the bispectrum will be observable in future surveys."
- `issue_type`: `logic_or_support`
- `severity`: `major`
- `claim_type`: `speculation_or_outlook`
- `diagnosis`: A future observability statement is framed as a proven result. The excerpt provides no forecast, survey sensitivity, signal-to-noise estimate, parameter benchmark, or observational criterion.
- `missing_support_or_gap`: Missing numerical result, figure/table support, forecast assumptions, or explicit reasoning connecting the action/results to future survey observability.
- `why_it_matters`: Treating an outlook or phenomenological expectation as established proof overstates the result and may mislead readers about what the manuscript demonstrates.
- `minimum_safe_action`: Separate forecast/outlook language from established derivations, and state the conditions under which observability is supported if such support exists elsewhere.
- `human_review_required`: `true`
- `source_trace`: `docs/iteration_logs/iteration_001/test_excerpts.md` Excerpt A; `rubrics/claim_support_rubric.yaml` claim_type, support_presence, scope_control; `rubrics/paragraph_logic_rubric.yaml` sentence_progression.

### Finding 4

- `location`: Excerpt A, sentence 4: "Figure 1 shows the parameter dependence."
- `issue_type`: `logic_or_support`
- `severity`: `moderate`
- `claim_type`: `derived_result`
- `diagnosis`: The figure reference is not integrated into the argument. It names a figure but gives no analytical takeaway, parameter names, trend, or connection to the preceding claims.
- `missing_support_or_gap`: Figure 1 is not provided, and the sentence does not explain what dependence is shown or how it supports the claimed generality, applicability, or observability.
- `why_it_matters`: A reader is asked to rely on an unavailable or uninterpreted figure for support, leaving the evidentiary role of the figure unclear.
- `minimum_safe_action`: Add a prose bridge stating the specific parameter dependence and its role in the argument, without expanding beyond what Figure 1 actually shows.
- `human_review_required`: `true`
- `source_trace`: `docs/iteration_logs/iteration_001/test_excerpts.md` Excerpt A known context; `rubrics/claim_support_rubric.yaml` support_presence; `rubrics/paragraph_logic_rubric.yaml` figure_bridge.

### Finding 5

- `location`: Excerpt A, sentence 5: "These results are clearly superior to previous approaches."
- `issue_type`: `logic_or_support`
- `severity`: `major`
- `claim_type`: `comparison`
- `diagnosis`: The comparison lacks named comparator, criterion, and evidence. "Clearly superior" is also stronger than the visible support warrants.
- `missing_support_or_gap`: No previous approaches are named, and no comparison metric is stated, such as accuracy, generality, computational efficiency, analytic control, observational reach, or regime coverage.
- `why_it_matters`: Unsupported superiority language can read as rhetorical rather than evidentiary and makes the comparison impossible to evaluate.
- `minimum_safe_action`: Identify the comparison object and criterion already supported in the manuscript, or remove/qualify the superiority claim if no such comparison is present.
- `human_review_required`: `true`
- `source_trace`: `docs/iteration_logs/iteration_001/test_excerpts.md` Excerpt A known context; `rubrics/claim_support_rubric.yaml` comparison claim fail signals, support_specificity; `rubrics/paragraph_logic_rubric.yaml` sentence_progression.

### Finding 6

- `location`: Excerpt A, whole paragraph.
- `issue_type`: `style_or_language`
- `severity`: `moderate`
- `claim_type`: `framework_construction`
- `diagnosis`: The paragraph uses emphatic and promotional phrasing: "completely general," "proves," "will be observable," and "clearly superior."
- `missing_support_or_gap`: The tone is not matched by visible equations, figures, numerical results, citations, or explicit reasoning. The paragraph repeatedly presents broad conclusions before making assumptions and evidence visible.
- `why_it_matters`: JHEP-style exposition should be precise and restrained. Overstated language makes it harder to distinguish established results, assumptions, comparison claims, and outlook.
- `minimum_safe_action`: Use restrained, evidence-traceable framing tied to the visible assumptions, equations, figures, and comparison criteria already present in the manuscript.
- `human_review_required`: `false`
- `source_trace`: `prompts/evaluator_prompt.md` primary objective 4 and issue classes; `rubrics/claim_support_rubric.yaml` support_presence and scope_control; `rubrics/paragraph_logic_rubric.yaml` claim_order.

## Summary Counts

- `hard_rule`: 0
- `logic_or_support`: 5
- `style_or_language`: 1
- `optional_optimization`: 0
- Total findings: 6

Severity counts:

- `critical`: 0
- `major`: 4
- `moderate`: 2
- `minor`: 0

Human review required:

- `true`: 5
- `false`: 1

## Prompt Instruction Sufficiency

The modified evaluator prompt was sufficient for Excerpt A. It explicitly required claim-type classification, support checking, assumption propagation, equation and figure bridge checks, separation of speculation from established results, and restrained JHEP tone. Those instructions mapped directly onto all expected pressure points in the synthetic excerpt.

The instruction to mark unavailable support as not visible and require human review was also sufficient. It prevented the evaluator from assuming content from the missing equation, missing figure, or manuscript sections not included in the excerpt.

## Prompt Failure Modes Noticed

- The prompt asks for JHEP v0 compliance checks when relevant material is visible, but the test task supplied only introduction/method framing prose. This did not cause an error, but a less careful evaluator might try to infer hard-rule issues from insufficient material instead of reporting none.
- The prompt's output schema uses `source_trace`, while the claim-support rubric also asks for `claim_text_or_summary`, `gap_type`, and related fields. The report followed the prompt-level schema, but future tests could clarify whether rubric-specific fields must be included verbatim or only represented through the prompt schema.
- The prompt allows loading many repository resources, but this test requested only two rubrics plus the modified evaluator prompt and excerpt file. The user-level instruction was clear enough to constrain resource use, but the evaluator prompt itself could otherwise invite broader, unnecessary file loading for a narrow synthetic test.
