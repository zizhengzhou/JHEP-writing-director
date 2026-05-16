# Human review workflow

## When human review is mandatory

- support may exist outside the provided excerpt
- scientific meaning could change under revision
- scope or caveat is scientifically ambiguous
- compliance status depends on external submission metadata
- AI disclosure status is unknown

## Suggested flow

1. Run Evaluator on a section or full draft.
2. Triage findings into hard-rule, logic/support, style, and optional items.
3. Ask a human author to resolve scientific ambiguities.
4. Run Worker only on explicitly approved local edits.
5. Run Verification to check that the worker did not change meaning.
6. Archive findings and revisions with source trace.
