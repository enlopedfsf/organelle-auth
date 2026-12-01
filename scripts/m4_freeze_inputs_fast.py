#!/usr/bin/env python3
"""Fast deterministic paired splitter; uses pigz for parallel output compression."""
import argparse, gzip, hashlib, json, subprocess
from pathlib import Path

SALT = "m4-hybrid-v1"

def canon(header):
    token = header.split(None, 1)[0].decode().rstrip("\n\r")
    if token.startswith("@"): token = token[1:]
    if token.endswith("/1") or token.endswith("/2"): token = token[:-2]
    return token

def recs(path):
    with gzip.open(path, "rb") as h:
        while True:
            b = [h.readline() for _ in range(4)]
            if not b[0]: return
            if any(not x for x in b) or not b[0].startswith(b"@"): raise ValueError("malformed FASTQ")
            yield b

def digest(path):
    d = hashlib.sha256()
    with open(path, "rb") as h:
        for b in iter(lambda: h.read(1<<20), b""): d.update(b)
    return d.hexdigest()

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--r1",type=Path,required=True); ap.add_argument("--r2",type=Path,required=True); ap.add_argument("--out-dir",type=Path,required=True); ap.add_argument("--manifest",type=Path,required=True); ap.add_argument("--label",required=True); a=ap.parse_args()
    a.out_dir.mkdir(parents=True, exist_ok=True); a.manifest.parent.mkdir(parents=True, exist_ok=True)
    outs={k:a.out_dir/f"{a.r1.stem}.{k}.fastq.gz" for k in ("train.R1","train.R2","heldout.R1","heldout.R2")}
    ps={k:subprocess.Popen(["/home/iris-hp/miniconda3/bin/pigz","-1","-p","8","-c"],stdin=subprocess.PIPE,stdout=open(p,"wb")) for k,p in outs.items()}
    counts={k:0 for k in outs}; left=recs(a.r1); right=recs(a.r2)
    for n,(x,y) in enumerate(zip(left,right),1):
        i,j=canon(x[0]),canon(y[0])
        if i!=j: raise ValueError(f"mate mismatch at {n}")
        bucket=int(hashlib.sha256(f"{SALT}\t{i}".encode()).hexdigest()[:8],16)%10
        g="heldout" if bucket<2 else "train"
        for k,z in ((f"{g}.R1",x),(f"{g}.R2",y)): ps[k].stdin.write(b"".join(z)); counts[k]+=1
    for k,p in ps.items():
        p.stdin.close()
    for p in ps.values():
        rc = p.wait()
        if rc != 0:
            raise RuntimeError(f"pigz exited with status {rc}")
    result={"label":a.label,"inputs":{"r1":str(a.r1),"r2":str(a.r2)},"outputs":{k:str(v) for k,v in outs.items()},"pair_counts":counts,"sha256":{k:digest(v) for k,v in outs.items()},"rule":{"salt":SALT,"bucket":"first 8 SHA256 hex unsigned modulo 10; 0-1 heldout, 2-9 train","pair_preservation":True}}
    a.manifest.write_text(json.dumps(result,indent=2)+"\n")
if __name__ == "__main__": main()
