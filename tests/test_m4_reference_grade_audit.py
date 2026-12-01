import json
from pathlib import Path


ROOT = Path(__file__).parents[1]
M4_SOURCE = ROOT / "docs/evidence/m4-reference-grade-audit/evidence/source"
M4_ADR = ROOT / "docs/decisions/m4-route-selection-and-grade-cap.md"


def test_candidate_ceiling_and_blockers():
    dominance = json.loads((M4_SOURCE / "m4-1/dominance.json").read_text())
    by_taxon = {entry["taxon"]: entry for entry in dominance}
    plant = by_taxon["plant"]
    animal = by_taxon["animal"]

    for record in (plant, animal):
        assert record["status"] == "INCONCLUSIVE"
        assert record["assembly_grade"] == "CANDIDATE"
        assert record["decision"] == "NOT_APPLICABLE"
        assert record["topology_claim"] == "PROHIBITED"
        assert record["cycloneseq"] == "PENDING_REAL_DATA"

    assert plant["preregistered_numeric_winners"] == ["R1P1"]
    assert animal["scientific_outcome"] == "CONDITIONAL"

    callability = json.loads(
        (M4_SOURCE / "plant-callability/common-callability-summary.json").read_text()
    )
    assert callability["leaders"] == ["R1P1"]
    assert callability["answer"] == "RETAINS_SOLE_LEAD"
    assert callability["decision"] == "NOT_APPLICABLE"
    assert callability["cycloneseq"] == "PENDING_REAL_DATA"
    assert callability["parent_m4_result_modified"] is False

    adr_text = M4_ADR.read_text()
    for token in (
        "assembly_grade=CANDIDATE",
        "status=INCONCLUSIVE",
        "decision=NOT_APPLICABLE",
        "TOPOLOGY_INCONCLUSIVE",
        "CYCLONESEQ_PENDING_REAL_DATA",
        "PRODUCTION_THRESHOLDS_NOT_CONFIGURED",
    ):
        assert token in adr_text
