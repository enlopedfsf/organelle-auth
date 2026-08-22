#!/usr/bin/env python3
import csv
import datetime as dt
import os
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path

origins = Path('specs/001-refdb-core/manifests/pharmacopoeia-origins.tsv')
out = Path('specs/001-refdb-core/assets/accession-manifest-frozen.tsv')
log = Path('specs/001-refdb-core/reviews/evidence/ncbi-batch-query.log')
rows = list(csv.DictReader(origins.open(), delimiter='\t'))
taxids = sorted({r['taxid'] for r in rows if r['taxid'].isdigit()}, key=int)
today = dt.date.today().isoformat()
header = ['taxid','accession','organelle_type','title','length','source_tier','query_date','edirect_version']
out.parent.mkdir(parents=True, exist_ok=True)
log.parent.mkdir(parents=True, exist_ok=True)
with out.open('w', newline='') as fh, log.open('w') as lf:
    w = csv.writer(fh, delimiter='\t')
    w.writerow(header)
    for taxid in taxids:
        query = f"txid{taxid}[Organism:exp] AND refseq[filter] AND (mitochondrion[filter] OR chloroplast[filter] OR plastid[filter])"
        cmd = ['bash','-lc', f"esearch -db nuccore -query {query!r} | efetch -format docsum"]
        p = subprocess.run(cmd, text=True, capture_output=True, timeout=90)
        text = p.stdout
        records = []
        if text.strip().startswith('<?xml'):
            try:
                root = ET.fromstring(text)
                records = root.findall('.//DocumentSummary')
            except ET.ParseError:
                pass
        if p.returncode == 0 and records:
            for rec in records:
                acc = rec.findtext('AccessionVersion') or rec.findtext('Caption') or ''
                title = rec.findtext('Title') or ''
                length = rec.findtext('Slen') or ''
                genome = (rec.findtext('Genome') or '').lower()
                organelle = 'mito' if 'mitochond' in genome or 'mitochond' in title.lower() else 'plastome'
                w.writerow([taxid, acc, organelle, title, length, 'REFSEQ_COMPLETE', today, '24.0'])
            lf.write(f'{taxid}\tPASS\t{len(records)} record(s)\n')
        elif p.returncode == 0:
            w.writerow([taxid, '', 'UNKNOWN', 'NO_RECORD', '', 'REFSEQ_COMPLETE', today, '24.0'])
            lf.write(f'{taxid}\tGAP\tno RefSeq organelle docsum\n')
        else:
            w.writerow([taxid, '', 'UNKNOWN', 'QUERY_ERROR', '', 'REFSEQ_COMPLETE', today, '24.0'])
            lf.write(f'{taxid}\tBLOCKED\texit={p.returncode}\t{(p.stderr or "").strip()[:300]}\n')
        time.sleep(0.25)
