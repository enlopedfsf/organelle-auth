#!/usr/bin/env python3
import csv
import subprocess
from pathlib import Path

manifest = Path('specs/001-refdb-core/assets/accession-manifest-frozen.tsv')
out_dir = Path('specs/001-refdb-core/assets/mini')
out_dir.mkdir(parents=True, exist_ok=True)
rows = list(csv.DictReader(manifest.open(), delimiter='\t'))
by_taxid = {}
for r in rows:
    by_taxid.setdefault(r['taxid'], r)
supp = Path('specs/001-refdb-core/assets/mini/supplemental-diagnostic-accessions.tsv')
if supp.exists():
    for r in csv.DictReader(supp.open(), delimiter='\t'):
        by_taxid.setdefault(r['taxid'], r)
targets = [('DIAG-1A','4054'),('DIAG-1B','44588'),('DIAG-2A','108544'),('DIAG-2B','108546'),('DIAG-3A','44586'),('DIAG-3B','4054'),('DIAG-4A','82528'),('DIAG-4B','4222'),('DIAG-5A','34875'),('DIAG-5B','9925'),('PHARM-1','4054'),('PHARM-2','44586'),('PHARM-3','108544'),('PHARM-4','4222'),('PHARM-5','34875')]
selected = []
for role, taxid in targets:
    if taxid not in by_taxid:
        raise SystemExit(f'MISSING_TARGET taxid={taxid} role={role}')
    r = by_taxid[taxid].copy(); r['role'] = role; selected.append(r)
with (out_dir / 'fixture-inputs.tsv').open('w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['role','taxid','accession','organelle_type','title'], delimiter='\t')
    w.writeheader(); w.writerows({k:r[k] for k in w.fieldnames} for r in selected)
ids = ','.join(dict.fromkeys(r['accession'] for r in selected))
p = subprocess.run(['efetch','-db','nuccore','-id',ids,'-format','fasta'], text=True, capture_output=True, timeout=180)
if p.returncode != 0 or not p.stdout.startswith('>'):
    raise SystemExit(f'EFETCH_FAILED exit={p.returncode} stderr={p.stderr[-500:]}')
(out_dir / 'mini-fixture.fasta').write_text(p.stdout)
print(f'target_roles={len(selected)} unique_accessions={len(set(r["accession"] for r in selected))} fasta_bytes={len(p.stdout.encode())}')
