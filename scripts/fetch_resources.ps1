$ErrorActionPreference = "Stop"

$sources = @(
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/JHEP/JHEP_author.jsp"; out = "resources/raw/official_jhep/JHEP_author.jsp.html" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/JHEP_TeXclass.jsp"; out = "resources/raw/official_jhep/JHEP_TeXclass.jsp.html" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/helpLoader.jsp?pgType=submissionFAQ"; out = "resources/raw/official_jhep/submissionFAQ.html" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/keywordsList.jsp"; out = "resources/raw/official_jhep/keywordsList.jsp.html" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/JHEP-author-manual.pdf"; out = "resources/raw/official_jhep/JHEP-author-manual.pdf" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/jheppub.sty"; out = "resources/raw/official_jhep/jheppub.sty" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/JHEP.bst"; out = "resources/raw/official_jhep/JHEP.bst" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/example.tar.gz"; out = "resources/raw/official_jhep/example.tar.gz" },
  @{ category = "official_jhep"; url = "https://jhep.sissa.it/jhep/help/JHEP/TeXclass/DOCS/JHEP-author-doc.tar.gz"; out = "resources/raw/official_jhep/JHEP-author-doc.tar.gz" },
  @{ category = "public_peer_review"; url = "https://scipost.org/SciPostPhysCommRep/refereeing"; out = "resources/raw/public_peer_review/SciPostPhysCommRep_refereeing.html" },
  @{ category = "public_peer_review"; url = "https://scipost.org/SciPostPhysRev/refereeing"; out = "resources/raw/public_peer_review/SciPostPhysRev_refereeing.html" },
  @{ category = "public_peer_review"; url = "https://scipost.org/SciPostPhysCodeb/refereeing"; out = "resources/raw/public_peer_review/SciPostPhysCodeb_refereeing.html" },
  @{ category = "public_peer_review"; url = "https://f1000research.com/about"; out = "resources/raw/public_peer_review/F1000Research_about.html" }
)

$dirs = @(
  "resources/raw/official_jhep",
  "resources/raw/public_peer_review",
  "resources/extracted/official_jhep",
  "resources/extracted/public_peer_review"
)

foreach ($dir in $dirs) {
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
}

foreach ($source in $sources) {
  Write-Host "Downloading $($source.url)"
  Invoke-WebRequest -UseBasicParsing -Uri $source.url -OutFile $source.out
}

Write-Host "Finished fetching resources."
