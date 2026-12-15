import argparse, json
from pathlib import Path
from .clinvar import fetch_variation_summary
from .reporting import write_outputs

def main():
    p=argparse.ArgumentParser(description="Retrieve public ClinVar variant summaries")
    p.add_argument("--ids",required=True,help="Comma-separated numeric ClinVar Variation IDs")
    p.add_argument("--out",default="results")
    a=p.parse_args(); ids=[x.strip() for x in a.ids.split(",") if x.strip()]
    if not ids: p.error("Provide at least one Variation ID")
    records=[]; errors=[]
    for vid in ids:
        try:
            print(f"Fetching ClinVar Variation ID {vid}...")
            records.append(fetch_variation_summary(vid))
        except Exception as e:
            errors.append({"variation_id":vid,"error":str(e)}); print(f"ERROR {vid}: {e}")
    Path(a.out).mkdir(parents=True,exist_ok=True)
    if records: write_outputs(records,a.out)
    (Path(a.out)/"retrieval_errors.json").write_text(json.dumps(errors,indent=2),encoding="utf-8")
    print(f"Retrieved {len(records)} record(s); {len(errors)} error(s). Outputs: {a.out}/")
    if errors and not records: raise SystemExit(1)

if __name__=="__main__": main()
