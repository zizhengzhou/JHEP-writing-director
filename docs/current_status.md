# Current status

This document records what is already complete, what is usable now, and what remains future work.

## Completed in the current repository

- Git repository initialized and committed
- installable Codex skill structure created
- role split defined for evaluator, worker, and verification
- prompt contracts drafted and made self-contained for runtime use
- initial JHEP hard-rule files created
- initial rubrics created
- official JHEP source materials downloaded locally
- extracted text and resource manifest generated
- installation, contribution, and licensing documents added
- best-practice paper workflow documented
- initial candidate inventory created for best-practice paper extraction
- arXiv source archives and ar5iv HTML snapshots downloaded for six JHEP-priority candidate papers
- six initial best-practice paper cards drafted
- paper-card pattern synthesis drafted
- evaluator and worker prompts updated from the paper-card synthesis
- two traceable prompt-testing iterations completed with evaluator and worker subagents
- minimal self-contained user-facing runtime package added under `dist/jhep-writing-director/`
- runtime prompt design documented: user-facing prompts must not require loading other repository files
- release check script added for self-contained runtime packages

## Usable now

The current skill can already be used for a first-pass conservative review workflow when the input includes relevant manuscript text or source files.

Supported now:

- title and abstract rule checking
- keyword rule checking when keyword text is present
- numeric-reference style checking
- figure-caption and text-reference checking
- packaging checks when TeX/archive files are supplied
- unsupported-claim and logic-gap diagnosis
- constrained local revision after explicit issue targeting
- verification of obvious role-boundary violations

## Usable with caution

- submission-package checks depend on the actual archive or source tree being available
- first-page abstract checks may require rendered layout or trustworthy source structure
- dpi/font embedding checks depend on inspectable figure assets

## Not yet populated

- final best-practice paper cards
- real-manuscript prompt regression examples
- peer-review pattern cards
- worked evaluator examples
- worked worker revision examples
- dedicated verifier script

## Known current boundary

Public peer-review fetching is incomplete because some SciPost pages are challenge-protected. The current skill does not rely on those blocked pages.

## Recommended next operational step

Test the current skill on a small number of real manuscript excerpts and record failures before expanding the resource base.
