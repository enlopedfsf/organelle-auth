#!/usr/bin/env python3
"""Run and record deterministic ONT recruitment against rotated CM084263 references."""
import argparse, hashlib, json, shutil, subprocess, time
from pathlib import Path

def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--reads', required=True)
    ap.add_argument('--reference', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--threads', type=int, default=4)
    ap.add_argument('--run', action='store_true', help='execute minimap2; otherwise write a resumable manifest')
    args = ap.parse_args()
    reads, ref, out = map(Path, (args.reads, args.reference, args.output))
    if not all(p.is_file() and p.stat().st_size > 0 for p in (reads, ref)):
        raise SystemExit('reads/reference must exist and be non-empty')
    out.parent.mkdir(parents=True, exist_ok=True)
    exe = shutil.which('minimap2')
    version = subprocess.run([exe, '--version'], text=True, capture_output=True).stdout.strip() if exe else None
    cmd = [exe or 'minimap2', '-x', 'map-ont', '-c', '--cs=long', '--secondary=yes', '-N', '20', '-p', '0.5', '-t', str(args.threads), str(ref), str(reads)]
    manifest = {'schema_version':'animal-long-read-recruitment-0.1','experimental_only':True,'platform':'ONT','taxon_group':'animal','target':'mitome','status':'PENDING_USER_RUN','reads':{'path':str(reads),'bytes':reads.stat().st_size,'sha256':sha256(reads)},'reference':{'path':str(ref),'bytes':ref.stat().st_size,'sha256':sha256(ref)},'output':str(out),'parameters':{'preset':'map-ont','secondary':'yes','max_secondary':20,'min_secondary_fraction':0.5,'cs':'long','threads':args.threads},'command':' '.join(cmd),'minimap2_version':version,'created_epoch':time.time()}
    if args.run:
        if not exe: raise SystemExit('minimap2 not found')
        with out.open('w') as fh:
            rc = subprocess.run(cmd, stdout=fh).returncode
        manifest['status'] = 'PASS' if rc == 0 and out.stat().st_size > 0 else 'FAIL'
        manifest['returncode'] = rc
        manifest['output_bytes'] = out.stat().st_size
        if manifest['status'] == 'PASS': manifest['output_sha256'] = sha256(out)
    manifest_path = out.with_suffix(out.suffix + '.manifest.json')
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps(manifest, indent=2))
    return 0 if manifest['status'] in ('PASS','PENDING_USER_RUN') else 2

if __name__ == '__main__': raise SystemExit(main())
