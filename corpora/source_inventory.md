# Source inventory

Access date for initial entries: 2026-05-16.

| Source | URL | Use | License / restriction note | Hard rules | Best-practice corpus | Peer-review corpus | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| JHEP author guidelines | [jhep.sissa.it/jhep/help/JHEP/JHEP_author.jsp](https://jhep.sissa.it/jhep/help/JHEP/JHEP_author.jsp) | Official journal author guidance, submission expectations, front-matter rules | Public web help page; store structured summaries only | Yes | No | No | Local raw copy at `resources/raw/official_jhep/JHEP_author.jsp.html` |
| JHEP author manual PDF | [JHEP-author-manual.pdf](https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/JHEP-author-manual.pdf) | Official LaTeX, title page, abstract, keywords, figures, bibliography rules | Public PDF; store structured summaries only | Yes | No | No | Local raw copy at `resources/raw/official_jhep/JHEP-author-manual.pdf` |
| JHEP TeXclass help page | [JHEP_TeXclass.jsp](https://jhep.sissa.it/jhep/help/JHEP_TeXclass.jsp) | Official package and template hub for `jheppub.sty`, `JHEP.bst`, example files | Public help page; store URLs and metadata only | Yes | No | No | Local raw copy at `resources/raw/official_jhep/JHEP_TeXclass.jsp.html` |
| JHEP submission FAQ | [submissionFAQ](https://jhep.sissa.it/jhep/help/helpLoader.jsp?pgType=submissionFAQ) | Packaging, figure filenames, compilation, graphics advice | Public help page; store structured summaries only | Yes | No | No | Local raw copy at `resources/raw/official_jhep/submissionFAQ.html` |
| JHEP keyword list | [keywordsList.jsp](https://jhep.sissa.it/jhep/help/keywordsList.jsp) | Official keyword vocabulary | Public help page; store normalized keyword list if needed | Yes | No | No | Local raw copy at `resources/raw/official_jhep/keywordsList.jsp.html` |
| JHEP journal home / author-facing notice | [jhep.sissa.it](https://jhep.sissa.it/) | Cross-check template and guideline pointers | Public website | Possibly | No | No | Useful for navigation rather than rule extraction |
| SciPost refereeing guidelines | [SciPost Phys Comm Rep refereeing](https://scipost.org/SciPostPhysCommRep/refereeing) | Define constructive, polite, structured reviewer behavior | Public web page; do not treat as JHEP rule source | No | No | Yes | Local fetch currently blocked by challenge; see `resources/source_manifest.json` |
| SciPost public submission page example | [scipost_202412_00037v2](https://scipost.org/submissions/scipost_202412_00037v2/) | Example of public reports and author replies | Public submission page; extract patterns only | No | No | Yes | Use for report structure, issue typing, response patterns |
| SciPost public report attachment example | [report attachment](https://scipost.org/submissions/2301.02249v2/reports/1/attachment) | Example of standalone report text | Public attachment; extract short patterns only | No | No | Yes | Do not mirror full report text |
| F1000Research peer-review overview | [F1000Research about](https://f1000research.com/about) | Supplemental open-review process reference | Public site; domain is not close to JHEP, use cautiously | No | No | Yes | Local raw copy at `resources/raw/public_peer_review/F1000Research_about.html` |

## Intake rules

- Anything marked `Hard rules = Yes` may inform compliance checking.
- Best-practice papers must be converted into paper cards only.
- Public peer-review items may inform evaluator behavior only.
- Long text copying is out of scope for all categories.
