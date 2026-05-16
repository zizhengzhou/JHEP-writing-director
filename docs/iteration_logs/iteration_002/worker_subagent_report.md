target_span: "Original Excerpt E sentence"
revision_goal: "Remove unsupported high-strength language while preserving the benchmark interval, section 4 reference, and normalized rate R."
claim_type: "derived result / support statement"
constraints_preserved: "Benchmark interval 1 TeV < M < 3 TeV preserved; section 4 preserved; normalized rate R preserved; no new citations, assumptions, comparisons, or claims added."
revised_text: "In the benchmark interval 1 TeV < M < 3 TeV, the calculation in section 4 supports a stable prediction for the normalized rate R."
change_rationale: "Replaced 'proves' with restrained support language and removed the unsupported 'complete' and 'superior' evaluative claims. The revision keeps the original scope markers and the observable intact without adding scientific content."
human_review_note: "No human review is required for this local de-escalation."

prompt_assessment:
  instructions_sufficient: true
  why_sufficient: "The worker prompt and local JHEP guidance were enough to identify the permitted edit type: reduce overstatement, preserve scope markers, and avoid adding evidence."
  failure_modes:
    - "The prompt does not supply a broader manuscript context, so it cannot test whether 'stable prediction' is the strongest defensible phrasing outside this excerpt."
    - "If the source text had required a new justification for 'stable,' the prompt would have correctly forced escalation, but that was not needed here."
