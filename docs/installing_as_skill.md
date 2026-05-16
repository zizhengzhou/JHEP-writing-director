# Installing as a skill

The repository root is designed to be the skill directory.

## Expected install shape

```text
<codex-skills-dir>/
  jhep-writing-director/
    SKILL.md
    agents/openai.yaml
    prompts/
    rubrics/
    hard_rules/
    corpora/
    resources/
```

## After install

- Use `SKILL.md` as the trigger and behavior contract.
- Use local resources in `resources/` before browsing.
- Refresh source materials with `scripts/fetch_resources.ps1` and rebuild extracted text with `scripts/extract_resources.py` when source freshness matters.

## What an end user actually needs

For ordinary usage, the most important files are:

- `SKILL.md`
- `agents/openai.yaml`
- `prompts/`
- `hard_rules/`
- `rubrics/`
- `resources/extracted/official_jhep/`
- `resources/source_manifest.json`

The rest of the repository mainly supports development, auditing, and contribution.

## Contribution expectation

Installable use and contributor use should share the same files. Avoid a separate generated skill copy unless packaging later requires it.
