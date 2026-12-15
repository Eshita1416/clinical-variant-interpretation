"""ClinVar E-utilities client; retain provenance and missing values."""
from datetime import datetime, timezone
from typing import Any
import requests

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
HEADERS = {"User-Agent": "clinical-variant-interpretation-educational-project/1.0"}

class ClinVarError(RuntimeError):
    pass

def fetch_variation_summary(variation_id: str, timeout: int = 30) -> dict[str, Any]:
    if not str(variation_id).isdigit():
        raise ValueError("ClinVar Variation ID must be numeric.")
    response = requests.get(f"{BASE}/esummary.fcgi",
        params={"db": "clinvar", "id": str(variation_id), "retmode": "json"},
        headers=HEADERS, timeout=timeout)
    response.raise_for_status()
    payload = response.json()
    result = payload.get("result", {})
    uids = result.get("uids", [])
    if not uids or not result.get(uids[0]):
        raise ClinVarError(f"No ClinVar summary returned for Variation ID {variation_id}.")
    return normalize_record(str(variation_id), result[uids[0]])

def normalize_record(variation_id: str, record: dict[str, Any]) -> dict[str, Any]:
    germ = record.get("germline_classification") or {}
    genes = record.get("genes") or []
    traits = germ.get("trait_set_name") or record.get("trait_set_name") or []
    if isinstance(traits, str):
        traits = [traits]
    return {
        "variation_id": variation_id, "accession": record.get("accession"),
        "title": record.get("title"),
        "genes": sorted({g.get("symbol", "") for g in genes if g.get("symbol")}),
        "clinical_significance": germ.get("description") or "Not provided",
        "review_status": germ.get("review_status") or "Not provided",
        "conditions": traits, "last_evaluated": germ.get("last_evaluated"),
        "source_url": f"https://www.ncbi.nlm.nih.gov/clinvar/variation/{variation_id}/",
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "raw_summary": record
    }
