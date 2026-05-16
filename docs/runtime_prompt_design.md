# Runtime prompt design

The user-facing skill must be small and self-contained.

## Design rule

Runtime prompts must not tell the user or agent to load other repository files.

Do not write runtime instructions such as:

- read a resource file
- load a rubric file
- consult a corpus file
- use a source manifest
- open a prompt from another path

Instead, maintainers should first distill development resources into compact runtime rules, then embed those rules directly in the runtime prompt.

## Development versus runtime

Development materials may include:

- raw sources
- extracted text
- paper cards
- rubrics
- prompt test logs
- scripts
- source manifests

Runtime materials should include only:

- a self-contained `SKILL.md`
- optionally a short usage note

## Promotion workflow

1. Extract or update source material in the development repository.
2. Convert it into structured notes, paper cards, rubrics, or iteration logs.
3. Synthesize repeated patterns into concise runtime guidance.
4. Embed the guidance directly in the runtime `SKILL.md`.
5. Verify that the runtime package does not require any extra file.
6. Keep development evidence in the repository for audit, not runtime use.

## Release check

Before release, search the user-facing skill package for instructions that require loading external local files. The runtime package should remain usable when copied alone.

Maintainers can run:

```powershell
python scripts/check_runtime_self_contained.py
```
