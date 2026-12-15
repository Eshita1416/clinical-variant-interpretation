from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def write_outputs(records, out_dir="results"):
    out=Path(out_dir); (out/"reports").mkdir(parents=True,exist_ok=True)
    clean=[{k:v for k,v in r.items() if k!="raw_summary"} for r in records]
    (out/"variants.json").write_text(json.dumps(clean,indent=2,ensure_ascii=False),encoding="utf-8")
    rows=[{**r,"genes":"; ".join(r.get("genes",[])),"conditions":"; ".join(r.get("conditions",[]))} for r in clean]
    pd.DataFrame(rows).to_csv(out/"variants.csv",index=False)
    pd.DataFrame(columns=["variation_id","criterion","strength","direction","rationale","source_url","reviewer"]).to_csv(out/"evidence_ledger.csv",index=False)
    for r in clean:
        lines=[f"# Variant summary — {r.get('title') or r['variation_id']}","",
          f"- ClinVar Variation ID: {r['variation_id']}",f"- Accession: {r.get('accession')}",
          f"- Gene(s): {', '.join(r.get('genes',[])) or 'Not provided'}",
          f"- ClinVar clinical significance: {r.get('clinical_significance')}",
          f"- Review status: {r.get('review_status')}",
          f"- Condition(s): {', '.join(r.get('conditions',[])) or 'Not provided'}",
          f"- Last evaluated: {r.get('last_evaluated')}",f"- Retrieved UTC: {r.get('retrieved_at_utc')}",
          f"- Source: {r['source_url']}","","## ACMG/AMP assessment",
          "No independent classification is assigned. Add criterion-level evidence, rationale and citations to the evidence ledger, then obtain qualified expert review.",
          "","## Evidence gaps","Population frequency, transcript consequence, segregation, functional evidence and phenotype fit require independent review where relevant.",
          "","Educational research output only; not for clinical decision-making."]
        (out/"reports"/f"clinvar_{r['variation_id']}.md").write_text("\n".join(lines),encoding="utf-8")
    if clean:
        counts=pd.Series([r.get("clinical_significance","Not provided") for r in clean]).value_counts()
        fig,ax=plt.subplots(figsize=(9,5)); counts.plot(kind="bar",ax=ax)
        ax.set_title("ClinVar clinical significance in retrieved records"); ax.set_xlabel("ClinVar reported category"); ax.set_ylabel("Record count")
        plt.xticks(rotation=35,ha="right"); fig.tight_layout(); fig.savefig(out/"clinvar_significance.png",dpi=160); plt.close(fig)
