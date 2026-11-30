# evidence/sources/raw (owner: L05-research, DR-1)

These are the raw responses used to verify each source in `references.bib`. The verification table is in `docs/SOURCE_VERIFICATION.md`.

- `<doi>.crossref.json` is the response of `https://api.crossref.org/works/<doi>`.
- `<doi>.pubmed.txt` is the PubMed `efetch` abstract (`rettype=abstract`, `retmode=text`).
- In file names, the `/` of the DOI is replaced by `_`.
- Retrieved on 2026-11-30 with PowerShell `Invoke-WebRequest`. No API key was used and no personal e-mail was sent in any request.
- E-mail addresses were replaced with `[e-mail removed]` before the files were placed here (iron law 7). There is no other change, so the files are not byte-identical to the server responses.
