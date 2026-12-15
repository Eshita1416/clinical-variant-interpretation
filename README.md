# Clinical Variant Interpretation Using ACMG/AMP Guidelines

**Author:** Eshita1416  
**Project period:** November 2026 – December 2026  
**Status:** Educational research prototype

A reproducible Python workflow for retrieving public ClinVar variant records, extracting clinical assertions and review status, organizing available population-frequency and clinical evidence, and producing transparent variant summaries.

> **Important:** This is an educational research tool, not a clinical decision-support system. ClinVar classifications are reported as submitted/aggregated by ClinVar; this project does not independently establish a clinical classification. ACMG/AMP criteria require case-specific evidence and expert review. Missing evidence is never treated as evidence for or against pathogenicity.

## Features
- NCBI ClinVar E-utilities integration (no API key required for modest use).
- Retrieval by ClinVar Variation ID.
- Normalized output with accession, gene, clinical significance, review status, condition, and source link where returned.
- Explicit evidence ledger separating supporting, conflicting, and unavailable evidence.
- Conservative ACMG/AMP worksheet: records criteria only when a documented rationale is supplied; no automatic pathogenicity score.
- CSV and JSON exports, Markdown interpretation summaries, and a chart of retrieved ClinVar significance categories.
- Reproducible run metadata and unit tests.

## Quick start
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.cli --ids 17662 --out results
```

The ID above is an example query only. Verify the returned record and its current ClinVar status. Supply multiple numeric Variation IDs separated by commas. Results are retrieved live and can change as ClinVar is updated.

## Outputs
A successful run writes `results/variants.json`, `variants.csv`, `evidence_ledger.csv`, individual Markdown reports under `reports/`, and `clinvar_significance.png`. These files are generated from live API responses when the command is run; no fabricated result tables are committed as measured data.

## ACMG/AMP evidence worksheet
The software deliberately does not infer criteria such as PM2, PVS1, PS3, BS1, or PP1 solely from a ClinVar label. Record each criterion, strength, evidence description, source URL, and reviewer note. Conflicting assertions and missing fields remain visible.

## Data sources
- [NCBI ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/)
- [NCBI E-utilities documentation](https://www.ncbi.nlm.nih.gov/books/NBK25501/)
- [ACMG/AMP standards (Richards et al., 2015)](https://doi.org/10.1038/gim.2015.30)

## Limitations
This prototype does not perform transcript-aware HGVS normalization, read-level analysis, segregation analysis, functional assay assessment, or disease-specific expert-panel interpretation. It is not validated for patient care and must not be used to diagnose, screen, or guide treatment.

## Structure
```
src/                 API client, normalization, reporting, CLI
tests/               unit tests
docs/                methods and interview notes
results/             generated at runtime (git-ignored)
```

## Reproducibility
Save generated JSON with the run timestamp and source accession. Rerun before presenting results and state the retrieval date.
