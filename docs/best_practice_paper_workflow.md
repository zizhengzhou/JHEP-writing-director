# Best-practice paper workflow

This workflow turns published papers into structured writing-pattern resources for improving the JHEP Writing Director skill. The goal is not to imitate papers or store full text. The goal is to extract conservative, auditable writing practices that can improve Evaluator and Worker behavior.

## Roles

### Main agent

The main agent owns:

- workflow design
- corpus selection policy
- paper-card schema
- prompt and rubric updates after cards are reviewed
- final human-readable documentation

### Search/download sub agent

The search/download sub agent owns:

- finding candidate papers in the target fields
- locating arXiv IDs
- locating arXiv source URLs
- locating ar5iv or other HTML renderings when available
- recording source availability and access status

The sub agent must not decide final inclusion alone. It only prepares a candidate inventory for human or main-agent review.

## Target fields

Use the current project scope:

- particle physics
- quantum field theory
- cosmology
- phenomenology
- scattering amplitudes
- effective field theory
- astroparticle physics

Do not include condensed-matter papers unless the scope is explicitly changed later.

## Candidate discovery criteria

Prefer papers that are:

- published in JHEP, or very close to JHEP style
- widely respected for clarity or pedagogical exposition, not merely citation count
- relevant to the target fields
- careful about claim scope and validity regimes
- clear in abstract and introduction
- explicit in connecting equations, figures, tables, and conclusions
- restrained in conclusion and novelty claims

Avoid papers that are:

- influential but poorly written
- too idiosyncratic to generalize
- mainly useful for scientific content rather than writing pattern
- not available through stable bibliographic or arXiv links

## Acquisition outputs

For each candidate, record:

- title
- authors
- year
- field
- journal or venue
- reason selected
- arXiv ID
- arXiv abstract URL
- arXiv source URL, if available
- ar5iv or HTML URL, if available
- local source path, if downloaded
- local HTML path, if downloaded
- license or usage note
- suitability for paper-card extraction

Do not store long copied excerpts.

## Local storage policy

Use:

- `corpora/best_practice_paper_cards/candidate_inventory.md` for candidate metadata
- `resources/raw/best_practice_papers/` for downloaded arXiv source archives or HTML snapshots when appropriate
- `corpora/best_practice_paper_cards/*.yaml` for final structured paper cards

Raw paper resources should be used only to extract patterns. Do not use them as prompt text directly.

Follow `docs/best_practice_download_policy.md` before downloading source archives or HTML snapshots.

## Paper-card extraction workflow

1. Review candidate inventory.
2. Select a balanced initial set across target fields.
3. Inspect abstract, introduction, equation exposition, figures/tables, assumptions, conclusion, and references.
4. Fill a structured paper card from `paper_card_template.yaml`.
5. Keep entries paraphrased and pattern-level.
6. Mark `things_not_to_imitate` when a good paper contains field-specific habits that should not become a general style rule.
7. Record relevance to Evaluator and Worker separately.

## Prompt optimization workflow

After paper cards exist:

1. Identify repeated writing patterns across multiple cards.
2. Update rubrics only when a pattern improves diagnosis or safe revision.
3. Update prompts only by embedding compact behavioral instructions, not by referencing paper-card files or development paths.
4. Keep JHEP hard rules higher priority than paper-card patterns.
5. Add examples only after a pattern has been checked against at least two papers or explicitly accepted by a human reviewer.

## Review gates

Do not use a paper card to change prompts unless:

- source metadata is complete
- the card is structured and paraphrased
- no long text from the paper is copied
- the pattern is writing-related rather than a scientific-content rule
- the change does not allow Worker to add new scientific content

## Current status

The first sub-agent candidate search has produced an initial candidate inventory. The current skill should not depend on best-practice paper cards until at least a small reviewed batch exists.
