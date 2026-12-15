# Methods and evidence handling

## Data retrieval
The CLI calls NCBI E-utilities ESummary for each numeric ClinVar Variation ID. The request timestamp and ClinVar source URL are retained. The normalized record includes the accession, title, gene symbols, germline clinical significance, review status, condition names and last-evaluated date when present.

## Evidence categories
The output distinguishes (1) ClinVar's reported assertion, (2) reviewer-entered ACMG/AMP criterion evidence, and (3) information not available in the retrieved summary. The prototype does not translate a ClinVar assertion into ACMG/AMP criteria.

## Population frequency
The ESummary client currently does not retrieve or calculate population allele frequency. Frequency must be obtained from an appropriate population resource (for example gnomAD) using a validated genome build, chromosome, position, reference allele and alternate allele, then reviewed for ancestry and disease context. Until that integration is implemented, frequency is explicitly an evidence gap and must not be imputed as zero.

## ACMG/AMP
ACMG/AMP evidence codes are represented as a manual, provenance-required worksheet. Every entry requires a rationale and source URL. The program does not combine evidence strengths into a final pathogenicity category because correct application depends on disease mechanism, transcript, inheritance, phenotype, penetrance, and applicable expert specifications.

## Reproducibility
Run the CLI with one or more Variation IDs. Preserve generated JSON, retrieval timestamp, accession and output files. ClinVar content can change over time; rerun before presenting findings and cite the retrieval date.

## Scope and safety
This is a learning/portfolio project, not a clinical diagnostic tool. It is not validated for patient care and should not guide screening or treatment.
