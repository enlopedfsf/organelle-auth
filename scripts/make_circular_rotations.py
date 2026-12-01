#!/usr/bin/env python3
import argparse
from pathlib import Path

ap=argparse.ArgumentParser(); ap.add_argument('--fasta',required=True); ap.add_argument('--output',required=True); a=ap.parse_args()
lines=Path(a.fasta).read_text().splitlines(); seq=''.join(x.strip() for x in lines if not x.startswith('>')); n=len(seq)
with Path(a.output).open('w') as out:
    for i,off in enumerate((0,n//4,n//2,3*n//4)):
        out.write(f'>CM084263.1_rotation_{i}_offset_{off}\n{seq[off:]+seq[:off]}\n')
