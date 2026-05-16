# Official JHEP digest

This digest is a local working summary derived from the downloaded official JHEP materials in `resources/raw/official_jhep/`.

## Author-page rules repeatedly relevant to the skill

- Title, authors, affiliations, and email addresses must be clearly indicated.
- The abstract must fit on the first page.
- Formulae and references should be avoided in the title and abstract.
- Keywords must be chosen from the official JHEP keyword list.
- For theoretical and phenomenological papers, the author page states that authors should choose at least 2 and up to 4 keywords from the listed groups.
- The submission archive should contain only files needed for compilation and PDF production.
- If non-standard packages are used, they must be included.
- If BibTeX is used, the `.bbl` file must be included; the `.bib` file may help.
- Submission succeeds only if the source compiles on the JHEP server.

## Author-manual rules repeatedly relevant to the skill

- Use `article` with `11pt,a4paper` and `jheppub` when following the official package workflow.
- Title capitalization is restrained: capitalize only the first word, acronyms, and proper names.
- Tables and figures need captions below them and should be referenced in the text.
- Figures should not be collected at the end if they can be placed near first citation or on subsequent pages.
- Raster image resolution should be between 150 and 250 dpi; vector images with fonts should embed fonts.
- JHEP uses a number-only citation system.
- Each bibliography item should correspond to one work only.
- Repeated duplicate citations of the same article are not allowed.

## Submission FAQ rules repeatedly relevant to the skill

- Figure filenames are case-sensitive and must not contain spaces.
- If `.png`, `.jpg`, or `.pdf` figures are used, `\\pdfoutput=1` is required for pdflatex workflow.
- The master `.tex` file must be in the root directory of the submission archive.
- All figure files and needed bibliography files must be included in the archive.
- The archive should omit unnecessary files such as referee reports and unused figures.
- The archive size limit is stated as 10 MB on the FAQ page.

## Limits of this digest

- This is not a replacement for the raw source files.
- If a check may affect compliance, inspect the corresponding raw file and extracted text first.
