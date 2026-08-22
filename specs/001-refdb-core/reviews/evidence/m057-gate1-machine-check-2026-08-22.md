# M057 Gate-1 Machine Check Evidence — 2026-08-22

## Command

```bash
python3 - <<'PY'
import csv
p='specs/001-refdb-core/manifests/pharmacopoeia-origins.tsv'
rows=list(csv.DictReader(open(p), delimiter='\t'))
r=[x for x in rows if x['material_id']=='M057'][0]
print('M057 taxid=', r['taxid'])
print('M057 accepted_name=', r['accepted_name'])
print('M057 normalization_status=', r['normalization_status'])
print('M057 required_fields=', all(r[k] for k in ('taxid','accepted_name','normalization_status')))
print('M057 accession=', 'NOT_PRESENT_IN_FROZEN_ACCESSION_MANIFEST')
PY
```

## Output summary

```text
M057 taxid= 34649
M057 accepted_name= Olivierus martensii
M057 normalization_status= SYNONYM
M057 required_fields= True
M057 accession= NOT_PRESENT_IN_FROZEN_ACCESSION_MANIFEST
```

## Verdict

`BLOCKED` — this is a manifest-field precheck only. Gate 1 requires a frozen accession,
source metadata, observed checksum, taxonomy/organelle concordance, and retrieval provenance.
The accession manifest is not yet frozen, so this evidence MUST NOT be promoted to Gate-1
`PASS`. Classification: `operational` prerequisite missing (frozen manifest), not a biological
rejection.

Owner continuation rule (2026-08-22): once the accession manifest is frozen, execute the
normal Gate-1 workflow. If NCBI does not accept `Olivierus martensii`, retain the name in the
synonym layer; do not classify that taxonomy-layer outcome as a failure.

## Evidence hash

This file is hashed after commit and recorded in the Gate P evidence index.
