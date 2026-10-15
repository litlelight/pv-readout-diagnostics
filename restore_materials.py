"""Verify and restore the reviewer-only analysis bundle. Python standard library."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,zipfile,io
def sha(data):return hashlib.sha256(data).hexdigest()
def safe(s):
 p=PurePosixPath(s)
 if p.is_absolute() or '..' in p.parts or '\\' in s or ':' in s or p.as_posix()!=s:raise ValueError('Unsafe path: '+s)
 return p
def main():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path);p.add_argument('--verify-only',action='store_true');a=p.parse_args()
 root=Path(__file__).resolve().parent;idx=json.loads((root/'PACKAGE.json').read_text(encoding='utf-8'));seen={};held=[]
 if not a.verify_only and (a.output is None or a.output.exists()):p.error('Specify a new --output directory')
 for rel,entry in idx['visible'].items():
  safe(rel);data=(root/rel).read_bytes();assert len(data)==entry['bytes'] and sha(data)==entry['sha256'],rel
  if rel in idx['payload']:seen[rel]=data
 for rel,entry in idx['archives'].items():
  safe(rel);data=(root/rel).read_bytes();assert len(data)==entry['bytes'] and sha(data)==entry['sha256'],rel
  z=zipfile.ZipFile(io.BytesIO(data));held.append(z)
  for m in z.infolist():
   safe(m.filename);assert m.filename not in seen and m.filename in idx['payload'],m.filename
   data=z.read(m);seen[m.filename]=data
 assert set(seen)==set(idx['payload'])
 for rel,data in seen.items():
  entry=idx['payload'][rel];assert len(data)==entry['bytes'] and sha(data)==entry['sha256'],rel
 if not a.verify_only:
  a.output.mkdir(parents=True,exist_ok=False)
  for rel,data in seen.items():
   dest=a.output.joinpath(*safe(rel).parts);dest.parent.mkdir(parents=True,exist_ok=True)
   with dest.open('xb') as f:f.write(data)
 report=dict(state='passed',files=len(seen),sha256_size_crc_verified=True,extracted=not a.verify_only)
 for z in held:z.close()
 print(json.dumps(report))
if __name__=='__main__':main()
