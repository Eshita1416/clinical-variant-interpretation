import pytest
from src.evidence import make_evidence_row, summarize_evidence

def test_requires_rationale_and_source():
    with pytest.raises(ValueError):
        make_evidence_row("PM2","Moderate","supporting_pathogenic","","https://example.org")

def test_conflicting_evidence_remains_visible():
    rows=[make_evidence_row("PM2","Moderate","supporting_pathogenic","Documented rarity","https://example.org"),
          make_evidence_row("BS1","Strong","conflicting","Frequency threshold exceeded","https://example.org")]
    result=summarize_evidence(rows)
    assert len(result["supporting_pathogenic"])==1
    assert len(result["conflicting"])==1
    assert "Not assigned" in result["automated_classification"]
