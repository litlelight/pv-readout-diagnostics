"""Exploratory reviewer-requested analysis; CPU only, immutable original inputs.
Run from this folder locally. Portable reproduction uses --matrices and --out.
No training or model imports. E1 uses synchronized draws across all four arms.
"""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[key]='2'
from pathlib import Path
import argparse,json,hashlib
import numpy as np
import pandas as pd

def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def write(p,v):p.write_text(json.dumps(v,indent=2,allow_nan=False),encoding='utf-8')
def weights(n,L):
    rng=np.random.default_rng(20261015+L)
    ix=((rng.integers(0,n,size=(9999,(n+L-1)//L))[:,:,None]+np.arange(L))%n).reshape(9999,-1)[:,:n]
    w=np.zeros((9999,n));np.add.at(w,(np.repeat(np.arange(9999),n),ix.ravel()),1)
    return w,ix
def main():
    R=Path(__file__).resolve().parents[2]
    p=argparse.ArgumentParser();p.add_argument('--matrices',type=Path,default=R/'output/pv_readout_study_response_20261015/github_materials/analysis/readout_study');p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    idx=json.loads((a.matrices/'matrix_index.json').read_text());bound={};rows=[];seedrows=[];e3=[];site=[];draws={};checks=[]
    def get(stage,ds,band):
        g=next(g for g in idx['groups'] if (g['stage'],g['dataset'],g['band'])==(stage,ds,band))
        fp=a.matrices/g['file'];assert sha(fp)==g['sha256'];bound[g['file']]=sha(fp)
        with np.load(fp,allow_pickle=False) as z:d={k:z[k].copy() for k in z.files}
        return d
    for ds in ['unisolar','br_pvgen']:
        z0=get('E1_parent_last',ds,'short');z1=get('E1_parent_mean',ds,'short')
        for k in ['keys','dates','nn','c','seeds']:assert np.array_equal(z0[k],z1[k]),(ds,k)
        c=z0['c'][:,0];used=c!=0
        ss=np.concatenate([z0['ss'][used],z1['ss'][used]]);nn=np.concatenate([z0['nn'][used],z1['nn'][used]]);coef=np.r_[c[used],-c[used]]
        val=np.sqrt(ss.sum(1)/nn.sum(1));theta=float(val@coef)
        keys=[json.loads(k) for k in z0['keys'][used]]*2
        for seed in [42,2024,7,123,3407]:
            k=np.array([x[0]==seed for x in keys]);seedrows.append(dict(dataset=ds,seed=seed,interaction=float(val[k]@coef[k]*5)))
        for L in [1,3,7]:
            w,ix=weights(ss.shape[1],L)
            with np.errstate(invalid='ignore',divide='ignore'):boot=np.sqrt((w@ss.T)/(w@nn.T))@coef
            valid=boot[np.isfinite(boot)];invalid=9999-len(valid);assert invalid<=99,'Withhold inference when invalid draws exceed 1%'
            q=np.quantile(valid,[.025,.975]);pv=(1+int((abs(valid-theta)>=abs(theta)).sum()))/(len(valid)+1)
            rows.append(dict(dataset=ds,block_days=L,effect=theta,ci95_low=float(q[0]),ci95_high=float(q[1]),p=pv,invalid_draws=invalid))
            draws[f'{ds}_{L}']=boot
            # Independent scalar/index reconstruction, avoiding the weight-matrix path.
            for j in [0,1,17,51,1024,4096,7777,9997,9998]:
                direct=sum(float(coef[k])*float(np.sqrt(sum(ss[k,d] for d in ix[j])/sum(nn[k,d] for d in ix[j]))) for k in range(len(coef)))
                assert np.isclose(direct,boot[j],atol=1e-12,rtol=1e-12)
                checks.append(dict(dataset=ds,L=L,draw=j,absolute_error=abs(direct-boot[j])))
        # E3 absolute levels, deterioration and site/seed variability from original matrices.
        z=get('E3',ds,'short');point=np.sqrt(z['ss'].sum(1)/z['nn'].sum(1));kk=[json.loads(k) for k in z['keys']]
        frame=pd.DataFrame([dict(seed=k[0],arm=k[1],site=str(k[2]),nrmse=float(v)) for k,v in zip(kk,point)])
        frame.to_csv(a.out/f'e3_units_{ds}.csv',index=False)
        means=frame.groupby('arm').nrmse.mean()
        for arm,v in means.items():
            readout,intervention=arm.split(':',1)
            if readout not in ['last','mean']:continue
            e3.append(dict(dataset=ds,readout=readout,intervention=intervention,nrmse=v,change_from_baseline=v-means[readout+':baseline']))
        for (seed,sid),gg in frame.groupby(['seed','site']):
            m=gg.set_index('arm').nrmse.to_dict()
            for duration in ['1h','4h']:
                names=list(m)
                recent=next(n.split(':',1)[1] for n in names if n.startswith('last:') and 'recent' in n and duration in n and 'operational' in n)
                previous=next(n.split(':',1)[1] for n in names if n.startswith('last:') and 'previous' in n and duration in n and 'operational' in n)
                v=m['last:'+recent]-m['last:'+previous]-m['mean:'+recent]+m['mean:'+previous]
                site.append(dict(dataset=ds,seed=int(seed),site=sid,contrast='E3_'+duration,effect=v))
            site.append(dict(dataset=ds,seed=int(seed),site=sid,contrast='baseline_Last_minus_Mean',effect=m['last:baseline']-m['mean:baseline']))
    for L in [1,3,7]:
        group=sorted([r for r in rows if r['block_days']==L],key=lambda r:r['p']);prev=0
        for j,r in enumerate(group):prev=max(prev,min(1,r['p']*(2-j)));r['holm2_p']=prev
    # External per-site and leave-one-site-out descriptive effects.
    z=get('E5','pvdaq','combined');pt=np.sqrt(z['ss'].sum(1)/z['nn'].sum(1));kk=[json.loads(k) for k in z['keys']]
    df=pd.DataFrame([dict(seed=k[0],family=k[1],readout=k[2],site=k[3],band=k[4],nrmse=float(v)) for k,v in zip(kk,pt)])
    ext=[]
    for (seed,f,sid,band),g in df[df.family.isin(['mr','patch']) & df.band.isin(['short','long'])].groupby(['seed','family','site','band']):
        m=g.set_index('readout').nrmse;ext.append(dict(seed=int(seed),family=f,site=int(sid),band=band,effect=float(m['last']-m['mean'])))
    ef=pd.DataFrame(ext);ef.to_csv(a.out/'pvdaq_site_seed_effects.csv',index=False)
    loo=[]
    for (f,b),g in ef.groupby(['family','band']):
        for sid in sorted(g.site.unique()):loo.append(dict(family=f,band=b,omitted_site=int(sid),effect=float(g[g.site!=sid].effect.mean())))
    pd.DataFrame(loo).to_csv(a.out/'pvdaq_leave_one_site_out.csv',index=False)
    pd.DataFrame(e3).to_csv(a.out/'e3_absolute_metrics.csv',index=False);pd.DataFrame(site).to_csv(a.out/'diagnostic_site_seed_effects.csv',index=False)
    write(a.out/'parent_interaction.json',rows);pd.DataFrame(rows).to_csv(a.out/'parent_interaction.csv',index=False);pd.DataFrame(seedrows).to_csv(a.out/'parent_interaction_seeds.csv',index=False)
    np.savez_compressed(a.out/'parent_bootstrap.npz',**draws)
    write(a.out/'verification.json',dict(state='passed',analysis='post-review exploratory addendum; Holm2 separately for each block length; original Holm10/Holm4 unchanged',input_hashes=bound,scalar_reconstruction_checks=checks,training=False,gpu=False))
    print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
