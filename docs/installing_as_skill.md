# Installing as a skill

The recommended user-facing install target is `dist/jhep-writing-director/`.

## Expected install shape

```text
<codex-skills-dir>/
  jhep-writing-director/
    SKILL.md
    USAGE.md
```

## After install

- Use `SKILL.md` as the trigger and behavior contract.
- The packaged skill is self-contained and should not require any extra repository files during ordinary use.

## What an end user actually needs

For ordinary usage, the most important files are:

- `SKILL.md`
- `USAGE.md`

The rest of the repository mainly supports development, auditing, and contribution.

## For maintainers

The repository root remains the development workspace. Use it for source collection, prompt iteration, paper-card extraction, and audit logging. Do not ask ordinary users to install the full root tree.

## Contribution expectation

Contributor changes may touch development files, but release-ready runtime behavior must be promoted into `dist/jhep-writing-director/SKILL.md` as self-contained Markdown. Do not add runtime instructions that require loading `resources/`, `hard_rules/`, `corpora/`, `rubrics/`, `docs/`, or `prompts/`.
