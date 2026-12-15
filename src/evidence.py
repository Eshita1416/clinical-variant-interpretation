"""Evidence ledger. This module never infers clinical criteria from a ClinVar label."""
ACMG_CODES = set("PVS1 PS1 PS2 PS3 PS4 PM1 PM2 PM3 PM4 PM5 PM6 PP1 PP2 PP3 PP4 PP5 BA1 BS1 BS2 BS3 BS4 BP1 BP2 BP3 BP4 BP5 BP6 BP7".split())
DIRECTIONS = {"supporting_pathogenic","supporting_benign","conflicting","not_assessed"}

def make_evidence_row(criterion, strength, direction, rationale, source_url, reviewer=""):
    if criterion not in ACMG_CODES:
        raise ValueError(f"Unknown ACMG/AMP criterion: {criterion}")
    if direction not in DIRECTIONS:
        raise ValueError("Invalid evidence direction.")
    if not rationale.strip() or not source_url.strip():
        raise ValueError("Each criterion requires a rationale and source URL.")
    return {"criterion":criterion,"strength":strength,"direction":direction,
            "rationale":rationale,"source_url":source_url,"reviewer":reviewer}

def summarize_evidence(rows):
    return {key:[r for r in rows if r["direction"]==key] for key in
        ("supporting_pathogenic","supporting_benign","conflicting","not_assessed")} | {
        "automated_classification":"Not assigned — expert review required"}
