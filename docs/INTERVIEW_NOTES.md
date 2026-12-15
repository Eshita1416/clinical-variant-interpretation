# Interview preparation

## 60-second explanation
This Python educational workflow retrieves public ClinVar variant summaries through NCBI E-utilities, normalizes clinical assertions, review status, genes and conditions, and generates CSV/JSON tables, Markdown reports and a chart. It keeps ClinVar's submitted classification separate from an independently justified ACMG/AMP interpretation.

## Key concepts
- **ClinVar:** public archive of submitted interpretations of human genetic variants and their relationships to phenotypes.
- **ACMG/AMP:** framework for classifying sequence variants using evidence categories and strengths.
- **Review status:** ClinVar's indication of assertion review level; it is not the same as pathogenicity.
- **Population frequency:** must be interpreted with ancestry, penetrance, inheritance and disease prevalence in mind.
- **Conflicting evidence:** preserve disagreements rather than averaging them away.
- **Missing data:** unknown is not zero and is not benign.

## Likely interview questions
1. **Why ClinVar?** It provides public, accessioned variant interpretations with submitter and review-status context.
2. **Why not classify from a ClinVar label?** The label is an existing assertion, not the evidence itself. Independent classification requires criterion-level review.
3. **What does ACMG/AMP consider?** Population frequency, predicted loss of function, functional studies, segregation, de novo status, phenotype specificity and computational evidence.
4. **How do you handle conflicting evidence?** Retain all available assertions, dates and review status; document disagreement.
5. **Limitations?** No transcript-aware HGVS normalization, raw sequencing, family segregation, validated functional assays or disease-specific expert specifications.
6. **Future work?** Add gnomAD, transcript-aware normalization, disease-specific specifications, provenance-aware evidence entry and expert review.
7. **Clinically validated?** No. This is an educational prototype, not a patient-care tool.

## Demonstration
Run `python -m src.cli --ids <numeric_variation_id> --out results`. Open the CSV and Markdown report. Explain the difference between ClinVar's reported significance and an independently supported ACMG/AMP classification.
