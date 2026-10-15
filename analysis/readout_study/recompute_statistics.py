"""Portable CPU reproduction from paired daily SSE/count matrices.
No Torch, GPU, training, external file lookup, or modification of reference data.
"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='2'
from pathlib import Path
import json,hashlib,argparse
import numpy as np
HERE=Path(__file__).resolve().parent
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def holm(group,field):
 ordered=sorted(group,key=lambda r:r['centered_bootstrap_p'] if r['centered_bootstrap_p'] is not None else 1)
 prev=0
 for i,r in enumerate(ordered):
  r[field]=None
  if r['centered_bootstrap_p'] is not None:
   prev=max(prev,min(1,(len(group)-i)*r['centered_bootstrap_p']));r[field]=prev
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);args=p.parse_args()
 if args.out.exists():raise FileExistsError('Choose a new output directory; existing results are preserved')
 index=json.loads((HERE/'matrix_index.json').read_text());ref=json.loads((HERE/'reference.json').read_text())
 B=index['replicates'];results={'diagnostic':[],'external':[]};seedrows=[];all_draws={}
 for group in index['groups']:
  source=HERE/group['file'];assert sha(source)==group['sha256'],source
  with np.load(source,allow_pickle=False) as z:ss,nn,c,dates,seeds=(z[k] for k in ['ss','nn','c','dates','seeds'])
  assert np.isfinite(ss).all() and (ss>=0).all() and (nn>=0).all()
  point=np.sqrt(ss.sum(1)/nn.sum(1));theta=point@c;n=len(dates)
  for j,co in enumerate(group['contrasts']):
   for seed in [42,2024,7,123,3407]:
    keep=seeds==seed
    seedrows.append(dict(stage=group['stage'],dataset=group['dataset'],band=group['band'],contrast=co['name'],seed=seed,effect=float(point[keep]@c[keep,j]*5)))
  for L in index['block_days']:
   rng=np.random.default_rng(index['seed']+group['rng_offset']+L)
   starts=rng.integers(0,n,size=(B,(n+L-1)//L));ix=((starts[:,:,None]+np.arange(L))%n).reshape(B,-1)[:,:n]
   w=np.zeros((B,n),dtype=np.float64);np.add.at(w,(np.repeat(np.arange(B),n),ix.ravel()),1)
   draws=np.empty((B,c.shape[1]))
   for start in range(0,B,128):
    with np.errstate(divide='ignore',invalid='ignore'):m=np.sqrt((w[start:start+128]@ss.T)/(w[start:start+128]@nn.T))
    for j in range(c.shape[1]):
     used=c[:,j]!=0;draws[start:start+len(m),j]=m[:,used]@c[used,j]
   for j,co in enumerate(group['contrasts']):
    vals=draws[np.isfinite(draws[:,j]),j];invalid=B-len(vals);ok=invalid<=B*.01
    q=np.quantile(vals,[.025,.975]) if ok else [None,None]
    pv=float((1+np.count_nonzero(abs(vals-theta[j])>=abs(theta[j])))/(len(vals)+1)) if ok else None
    row=dict(stage=group['stage'],dataset=group['dataset'],band=group['band'],contrast=co['name'],primary=co['primary'],block_days=L,effect=float(theta[j]),ci95_low=None if q[0] is None else float(q[0]),ci95_high=None if q[1] is None else float(q[1]),centered_bootstrap_p=pv,invalid_replicates=invalid)
    results[group['family']].append(row)
    all_draws[f"{group['stage']}:{group['dataset']}:{group['band']}:{co['name']}:block{L}"]=draws[:,j]
  print('Recomputed',group['stage'],group['dataset'],group['band'],flush=True)
 for L in index['block_days']:
  dg=[r for r in results['diagnostic'] if r['primary'] and r['block_days']==L];assert len(dg)==10;holm(dg,'holm_primary_p')
  eg=[r for r in results['external'] if r['block_days']==L];assert len(eg)==4;holm(eg,'holm4_p')
 issues=[];checked=0
 for family in results:
  def key(r):return tuple(r.get(k) for k in (['stage','dataset','band','contrast','block_days'] if family=='diagnostic' else ['contrast','block_days']))
  expected={key(r):r for r in ref[family] if 'effect' in r}
  assert set(map(key,results[family]))==set(expected)
  for r in results[family]:
   orig=expected[key(r)]
   for f in ['effect','ci95_low','ci95_high','centered_bootstrap_p','invalid_replicates','holm_primary_p' if family=='diagnostic' else 'holm4_p']:
    x,y=r.get(f),orig.get(f)
    if x is None or y is None:
     if x!=y:issues.append([key(r),f,x,y])
    elif not np.isclose(x,y,rtol=1e-10,atol=1e-11):issues.append([key(r),f,x,y])
   checked+=1
 if issues:raise AssertionError(issues[:10])
 args.out.mkdir(parents=True)
 (args.out/'recomputed.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
 (args.out/'paired_seed_effects.json').write_text(json.dumps(seedrows,indent=2),encoding='utf-8')
 np.savez_compressed(args.out/'bootstrap_draws.npz',**all_draws)
 report=dict(state='passed',rows_checked=checked,nonestimable_original_global_br_pvgen_retained_in_reference=True,matrices=len(index['groups']),replicates=B,blocks=index['block_days'],all_compared_fields_match=True,cpu_only=True,training_executed=False,raw_predictions_reaudited=False)
 (args.out/'verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report))
if __name__=='__main__':main()
