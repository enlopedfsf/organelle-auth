#!/usr/bin/env python3
import argparse, json, hashlib
from collections import Counter, defaultdict
from pathlib import Path

def sha256(p):
 h=hashlib.sha256();
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
 return h.hexdigest()

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--paf',required=True); ap.add_argument('--reference',required=True); ap.add_argument('--output',required=True); a=ap.parse_args()
 paf,ref,out=map(Path,(a.paf,a.reference,a.output)); rows=[]; mq=Counter(); reads=set(); targets=Counter(); spans=defaultdict(list)
 for line in paf.open():
  f=line.rstrip().split('\t')
  if len(f)<12: continue
  q,t,qs,qe,tl,ts,te,m=f[0],f[5],int(f[2]),int(f[3]),int(f[6]),int(f[7]),int(f[8]),int(f[11]); reads.add(q); mq['mapq0' if m==0 else 'mapq_positive']+=1; targets[t]+=1; spans[t].append((ts,te)); rows.append((q,t,qs,qe,tl,ts,te,m))
 def merged(x):
  z=sorted(x); n=0; end=-1
  for s,e in z:
   if s>end: n+=e-s; end=e
   elif e>end: n+=e-end; end=e
  return n
 coverage={k:{'aligned_bases_union':merged(v),'target_length':max((r[4] for r in rows if r[1]==k),default=0)} for k,v in spans.items()}
 d={'schema_version':'animal-recruitment-gate-0.1','experimental_only':True,'platform':'ONT','decision':'NOT_APPLICABLE','paf':{'path':str(paf),'bytes':paf.stat().st_size,'sha256':sha256(paf)},'unique_read_ids':len(reads),'alignment_records':len(rows),'mapq':dict(mq),'target_records':dict(targets),'target_coverage':coverage,'gate':'PASS_RECRUITMENT_PRESENT_MAPQ0_RETAINED' if rows and mq['mapq0'] else 'FAIL_NO_RECRUITMENT_OR_MAPQ0_LOST'}
 out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(d,indent=2)+'\n'); print(json.dumps(d,indent=2))
if __name__=='__main__': main()
