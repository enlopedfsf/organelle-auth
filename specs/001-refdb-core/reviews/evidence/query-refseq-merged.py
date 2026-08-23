#!/usr/bin/env python3
import csv
import datetime as dt
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

origins = Path('specs/001-refdb-core/manifests/pharmacopoeia-origins.tsv')
out = Path('specs/001-refdb-core/assets/accession-manifest-frozen.tsv')
gaps = Path('specs/001-refdb-core/assets/accession-manifest-gaps.tsv')
raw = Path('specs/001-refdb-core/assets/ncbi-batch-result.xml')
rows = list(csv.DictReader(origins.open(), delimiter='\t'))
taxids = sorted({r['taxid'] for r in rows if r['taxid'].isdigit()}, key=int)
kingdom_by_taxid = {r['taxid']: r['kingdom'] for r in rows if r['taxid'].isdigit()}
query = '(' + ' OR '.join(f'txid{t}[Organism:exp]' for t in taxids) + ') AND refseq[filter] AND (mitochondrion[filter] OR chloroplast[filter] OR plastid[filter]) AND complete genome[Title]'
cmd = ['bash','-lc', f"esearch -db nuccore -query {query!r} | efetch -format docsum"]
p = subprocess.run(cmd, text=True, capture_output=True, timeout=180)
raw.parent.mkdir(parents=True, exist_ok=True)
raw.write_text(p.stdout)
if p.returncode != 0:
    raise SystemExit(f'EDIRECT_FAILED exit={p.returncode} stderr={p.stderr[-500:]}')
records = []
for chunk in p.stdout.split('</DocumentSummarySet>'):
    if '<DocumentSummarySet' in chunk:
        try:
            records.extend(ET.fromstring(chunk + '</DocumentSummarySet>').findall('.//DocumentSummary'))
        except ET.ParseError:
            continue
today = dt.date.today().isoformat()
header = ['taxid','accession','organelle_type','title','length','source_tier','query_date','edirect_version']
out.write_text('')
with out.open('w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t')
    w.writerow(header)
    for rec in records:
        taxid = rec.findtext('TaxId') or ''
        if taxid not in kingdom_by_taxid:
            continue
        acc = rec.findtext('AccessionVersion') or rec.findtext('Caption') or ''
        title = rec.findtext('Title') or ''
        length = rec.findtext('Slen') or ''
        genome = (rec.findtext('Genome') or '').lower()
        organelle = 'mito' if 'mitochond' in genome or 'mitochond' in title.lower() else 'plastome'
        if kingdom_by_taxid.get(taxid) == 'PLANT' and organelle == 'mito':
            continue
        if kingdom_by_taxid.get(taxid) == 'ANIMAL' and organelle != 'mito':
            continue
        w.writerow([taxid, acc, organelle, title, length, 'REFSEQ_COMPLETE', today, '24.0'])
eligible_taxids = {line.split('\t', 1)[0] for line in out.read_text().splitlines()[1:] if line.strip()}
with gaps.open('w', newline='') as fh:
    w = csv.writer(fh, delimiter='\t')
    w.writerow(['taxid', 'kingdom', 'gap_reason', 'query_date'])
    for taxid in taxids:
        if taxid not in eligible_taxids:
            w.writerow([taxid, kingdom_by_taxid.get(taxid, 'UNKNOWN'), 'NO_ELIGIBLE_REFSEQ_ORGANELLE_RECORD', today])
print(f'taxids={len(taxids)} records={len(records)} exit={p.returncode}')
print(f'eligible_taxids={len(eligible_taxids)} gaps={len(taxids)-len(eligible_taxids)} query_chars={len(query)}')
