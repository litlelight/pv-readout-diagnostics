"""CPU reproduction of all control contrasts from daily sufficient matrices.

No training, model selection, or original provider data access. Refuses overwrites.
This verifies statistical transformation, not acquisition or training.
"""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='4'
import argparse,json,hashlib
from pathlib import Path
import numpy as np

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--reference',type=Path,default=Path(__file__).parent/'reference');ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
    ref=a.reference.resolve();a.out.mkdir(parents=True,exist_ok=False)
    for rel,h in json.loads((ref/'portable_hashes.json').read_text()).items():assert sha(ref/rel)==h,rel
    from semantic import check
    semantic=check(ref);assert semantic['state']=='passed'
    records=json.loads((ref/'matrices.json').read_text());original=json.loads((ref/'contrasts.json').read_text());lookup={r['id']:r for r in original};rows=[];cache={};sampled=0
    for rec in records:
        z=np.load(ref/rec['matrix']);assert sha(ref/rec['matrix'])==rec['sha256']
        ss=z['ss'];nn=z['nn'];coeff=z['coeff'];n=ss.shape[1];points=np.sqrt(ss.sum(1)/nn.sum(1))@coeff
        for L in (1,3,7):
            key=(rec['dataset'],tuple(z['dates']),L)
            if key not in cache:
                rng=np.random.default_rng(20261015+(100 if rec['dataset']=='unisolar' else 0)+L)
                starts=rng.integers(0,n,size=(9999,(n+L-1)//L))
                ix=((starts[:,:,None]+np.arange(L))%n).reshape(9999,-1)[:,:n]
                w=np.zeros((9999,n));np.add.at(w,(np.repeat(np.arange(9999),n),ix.ravel()),1)
                cache[key]=(w,ix)
            w,ix=cache[key]
            with np.errstate(divide='ignore',invalid='ignore'):metric=np.sqrt((w@ss.T)/(w@nn.T))
            for j,name in enumerate(z['names']):
                ident=f"{rec['stage']}:{rec['dataset']}:{rec['band']}:{name}:block{L}";source=lookup[ident];used=coeff[:,j]!=0
                good=np.isfinite(metric[:,used]).all(1);draws=metric[good][:,used]@coeff[used,j];bad=int((~good).sum())
                r={k:source[k] for k in ['id','stage','dataset','band','contrast','primary','block_days']};r.update(effect=float(points[j]),invalid_replicates=bad,ci95_low=None,ci95_high=None,centered_bootstrap_p=None,holm_primary_p=None)
                if bad<=99:
                    low,high=np.quantile(draws,[.025,.975]);r.update(ci95_low=float(low),ci95_high=float(high),centered_bootstrap_p=float((1+np.count_nonzero(abs(draws-points[j])>=abs(points[j])))/(len(draws)+1)))
                if rec['band']=='short':
                    full=np.full(9999,np.nan);full[good]=draws
                    for k in [0,1,2,10,100,1000,5000,9000,9998]:
                        den=nn[used][:,ix[k]].sum(1)
                        if (den==0).any():assert np.isnan(full[k])
                        else:
                            independent=sum(np.sqrt(ss[i,ix[k]].sum()/nn[i,ix[k]].sum())*coeff[i,j] for i in np.where(used)[0]);assert np.isclose(independent,full[k],rtol=1e-10,atol=1e-12)
                        sampled+=1
                rows.append(r)
    for L in (1,3,7):
        group=[r for r in rows if r['primary'] and r['block_days']==L];assert len(group)==12
        group.sort(key=lambda r:1 if r['centered_bootstrap_p'] is None else r['centered_bootstrap_p']);last=0
        for i,r in enumerate(group):
            if r['centered_bootstrap_p'] is not None:last=max(last,min(1,(12-i)*r['centered_bootstrap_p']));r['holm_primary_p']=last
    for r in rows:
        source=lookup[r['id']]
        for k in ['effect','ci95_low','ci95_high','centered_bootstrap_p','holm_primary_p','invalid_replicates']:
            if source[k] is None:assert r[k] is None,(r['id'],k)
            else:assert np.isclose(r[k],source[k],rtol=1e-10,atol=1e-12),(r['id'],k,r[k],source[k])
    assert len(rows)==len(original)
    (a.out/'contrasts.json').write_text(json.dumps(rows,indent=2,allow_nan=False))
    report=dict(state='passed',scientific_coefficient_check=semantic,contrast_rows=len(rows),bootstrap_replicates=9999,block_days=[1,3,7],primary_family='exploratory Holm12 per block length',scalar_short_draw_checks=sampled,all_matrix_draws_recomputed=True,raw_predictions_recomputed=False,gpu_used=False)
    (a.out/'verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=='__main__':main()
