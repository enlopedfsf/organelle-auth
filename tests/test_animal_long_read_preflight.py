import json
import subprocess
from pathlib import Path

import pytest


@pytest.mark.skipif(
    not Path("runs/output/animal-long-read-pilot/preflight.json").is_file(),
    reason="local animal long-read pilot run output is not tracked in git",
)
def test_animal_preflight_passed_real_inputs():
    d = json.loads(Path("runs/output/animal-long-read-pilot/preflight.json").read_text())
    assert d["status"] == "PASS"
    assert d["m2_status"]["assembly_grade"] == "DRAFT"
    assert d["decision"] == "NOT_APPLICABLE"
    assert d["cycloneseq"] == "PENDING_REAL_DATA"


def test_animal_preflight_passes_synthetic_inputs(tmp_path):
    reads = tmp_path / "reads.fastq"
    ref = tmp_path / "ref.fasta"
    meta = tmp_path / "meta.json"
    anchor = tmp_path / "anchor.fasta"
    status = tmp_path / "status.json"
    out = tmp_path / "out.json"

    reads.write_text("@r1\nACGT\n+\nIIII\n")
    ref.write_text(">ref\nACGT\n")
    meta.write_text("{}\n")
    anchor.write_text(">anchor\nACGT\n")
    status.write_text(
        json.dumps(
            {
                "sample_id": "WTM_NORMAL",
                "assembly_grade": "DRAFT",
                "decision": "NOT_APPLICABLE",
            }
        )
    )

    cmd = [
        "python3",
        "scripts/animal_long_read_preflight.py",
        "--reads",
        str(reads),
        "--reference",
        str(ref),
        "--metadata",
        str(meta),
        "--anchor",
        str(anchor),
        "--status",
        str(status),
        "--output",
        str(out),
    ]
    completed = subprocess.run(cmd, capture_output=True, text=True, check=False)
    assert completed.returncode == 0, completed.stderr
    d = json.loads(out.read_text())
    assert d["status"] == "PASS"
    assert d["m2_status"]["assembly_grade"] == "DRAFT"
    assert d["decision"] == "NOT_APPLICABLE"
    assert d["cycloneseq"] == "PENDING_REAL_DATA"


def test_animal_preflight_fails_missing_input(tmp_path):
    out = tmp_path / "out.json"
    cmd = ["python3", "scripts/animal_long_read_preflight.py", "--reads", str(tmp_path / "missing"),
           "--reference", "assets/reference_packs/tcm-animal-cm084263-v0.1/CM084263.1.fasta",
           "--metadata", "assets/reference_packs/tcm-animal-cm084263-v0.1/manifest.json",
           "--anchor", "runs/input/whitmania/m2_anchor/WTM_NORMAL_mitogenome.scaffold.fasta",
           "--status", "runs/input/whitmania/m2_anchor/WTM_NORMAL.assembly_qc.status.json", "--output", str(out)]
    assert subprocess.run(cmd).returncode == 2
    assert json.loads(out.read_text())["status"] == "FAIL"
