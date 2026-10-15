"""Publication-only figures and descriptive seed ordering; no fitting or new tests."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=argparse.ArgumentParser();p.add_argument('--materials',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
R=a.materials;O=a.out
O.mkdir(parents=True,exist_ok=False);(O/'figures').mkdir();(O/'tables').mkdir()
plt.rcParams.update({'font.family':'Arial','font.size':10,'axes.titlesize':11,'axes.labelsize':10,'xtick.labelsize':9,'ytick.labelsize':10,'legend.fontsize':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'svg.fonttype':'none'})
ref=json.loads((R/'analysis/readout_study/reference.json').read_text())['diagnostic'];new=json.loads((R/'analysis/additional_controls/reference/contrasts.json').read_text())
colors=['#146C94','#C4642E'];names={'unisolar':'UNISOLAR','br_pvgen':'BR-PVGen'}
def pick(rows,stage,ds,c):return next(r for r in rows if r['stage']==stage and r['dataset']==ds and r['band']=='short' and r['block_days']==7 and r['contrast']==c)
def save(fig,name):
 for ext in ['pdf','svg','png']:fig.savefig(O/'figures'/f'{name}.{ext}',dpi=200)
 plt.close(fig)
def point(ax,r,y,col):ax.errorbar(r['effect'],y,xerr=[[r['effect']-r['ci95_low']],[r['ci95_high']-r['effect']]],fmt='o',color=col,capsize=3,ms=5)
def forest_axes(ax,labels):
 ax.axvline(0,color='#777',ls='--',lw=.8);ax.set_yticks(range(len(labels)),labels);ax.invert_yaxis();ax.grid(axis='x',alpha=.15);ax.set_xlabel('Short-band nRMSE difference')
# Original horizon/readout data, with its original band intervals.
d=pd.read_csv(R/'results/figure_data/Figure7_horizon_and_backbone_readout.csv')
fig,ax=plt.subplots(2,2,figsize=(6.4,5.2),layout='constrained')
for i,ds in enumerate(names):
 for j,back in enumerate(['Multi-resolution','PatchTST readout']):
  q=d[(d.dataset==ds)&(d.backbone==back)&(d.panel=='curve')].sort_values('lead');y=q.delta_nrmse_last_minus_control.fillna(q.delta_nrmse_last_minus_mean)
  ax[0,i].plot(q.lead/4,y,color=colors[j],label=['MR','Matched Patch'][j])
  q=d[(d.dataset==ds)&(d.backbone==back)&(d.panel=='band')].set_index('band').loc[['short_1_4','middle_5_16','long_17_96']]
  v=q.delta_nrmse_last_minus_control.values;ax[1,i].errorbar(np.arange(3)+(j-.5)*.14,v,yerr=[v-q.day_block_ci_low.values,q.day_block_ci_high.values-v],fmt='o',capsize=3,color=colors[j])
 ax[0,i].set_title(f'({chr(97+i)}) {names[ds]}',loc='left');ax[0,i].set_xlabel('Forecast lead (h)');ax[0,i].set_xticks([0,6,12,18,24]);ax[0,i].legend(frameon=False)
 ax[1,i].set_title(f'({chr(99+i)}) Pooled bands',loc='left');ax[1,i].set_xticks(range(3),['Short','Middle','Long'])
 for b in ax[:,i]:b.axhline(0,color='#777',lw=.8,ls='--');b.grid(axis='y',alpha=.15);b.set_ylabel('Last − Mean nRMSE')
save(fig,'figure03_horizon')
fig,ax=plt.subplots(2,1,figsize=(6.4,4.3),layout='constrained')
for i,ds in enumerate(names):
 rr=[pick(ref,'E1_parent_last',ds,'Last_minus_Mean'),pick(ref,'E1_parent_mean',ds,'Last_minus_Mean'),pick(ref,'E2',ds,'Last_minus_all5_Random_mean')]
 for y,r in enumerate(rr):point(ax[i],r,y,colors[i])
 forest_axes(ax[i],['E1: Last parent','E1: Mean parent','E2: five Random positions']);ax[i].set_title(f'({chr(97+i)}) {names[ds]}',loc='left')
save(fig,'figure04_representation_position')
fig,ax=plt.subplots(figsize=(6.4,2.7),layout='constrained');labels=[]
for ds in names:
 for par in ['last','mean']:
  y=len(labels);labels.append(f'{names[ds]} / {par.title()} parent');r=pick(new,'Norm_parent_'+par,ds,'normalized_Last_minus_Mean');point(ax,r,y,colors[list(names).index(ds)]);raw=pick(ref,'E1_parent_'+par,ds,'Last_minus_Mean');ax.plot(raw['effect'],y,'x',color='#666',ms=7,label='Original raw point' if y==0 else None)
forest_axes(ax,labels);ax.legend(frameon=False,loc='upper right');save(fig,'figure05_norm_control')
fig,ax=plt.subplots(1,2,figsize=(6.4,3.5),layout='constrained')
for i,ds in enumerate(names):
 for j,(mode,label,col) in enumerate([('operational','Operational',colors[0]),('fixed_stats','Fixed statistics',colors[1]),('stats_only','Statistics only','#6D4C91')]):
  rr=[pick(ref,'E3',ds,f'recent_vs_previous_{w}_{mode}_Last_minus_Mean') for w in ['1h','4h']];v=np.array([r['effect'] for r in rr]);ax[i].errorbar(np.arange(2)+(j-1)*.17,v,yerr=[[r['effect']-r['ci95_low'] for r in rr],[r['ci95_high']-r['effect'] for r in rr]],fmt='o',color=col,label=label,capsize=3)
 ax[i].axhline(0,color='#777',ls='--',lw=.8);ax[i].set_xticks([0,1],['1 h gap','4 h gap']);ax[i].set_title(f'({chr(97+i)}) {names[ds]}',loc='left');ax[i].set_ylabel('Sensitivity contrast');ax[i].grid(axis='y',alpha=.15)
ax[0].legend(frameon=False,loc='upper left');save(fig,'figure06_input_sensitivity')
fig,ax=plt.subplots(figsize=(6.4,2.7),layout='constrained');labels=[]
for ds in names:
 for w in ['1h','4h']:
  y=len(labels);labels.append(f'{names[ds]} / {w[0]} h gap');point(ax,pick(new,'E3_matched_fill',ds,f'matched_fill_{w}_operational'),y,colors[list(names).index(ds)]);raw=pick(ref,'E3',ds,f'recent_vs_previous_{w}_operational_Last_minus_Mean');ax.plot(raw['effect'],y,'x',color='#666',ms=7,label='Original reconstruction' if y==0 else None)
forest_axes(ax,labels);ax.set_xlabel('Recent − previous-day sensitivity, Last relative to Mean');ax.legend(frameon=False,loc='lower right');save(fig,'figure07_matched_fill')
d=pd.read_csv(R/'analysis/review_addendum/reference/pvdaq_site_seed_effects.csv');fig,ax=plt.subplots(1,2,figsize=(6.4,3.4),layout='constrained')
for i,band in enumerate(['short','long']):
 for j,f in enumerate(['mr','patch']):
  for k,site in enumerate(sorted(d.site.unique())):
   q=d[(d.family==f)&(d.band==band)&(d.site==site)].sort_values('seed');x=k+(j-.5)*.25;ax[i].scatter(x+np.linspace(-.055,.055,len(q)),q.effect,color=colors[j],s=21,label=['MR','Matched Patch'][j] if k==0 else None);ax[i].plot([x-.075,x+.075],[q.effect.mean()]*2,color=colors[j],lw=2)
 ax[i].axhline(0,color='#777',ls='--',lw=.8);ax[i].set_xticks(range(3),[str(x) for x in sorted(d.site.unique())]);ax[i].set_xlabel('PVDAQ target system');ax[i].set_ylabel('Last − Mean nRMSE');ax[i].set_title(f'({chr(97+i)}) {band.title()} band',loc='left');ax[i].grid(axis='y',alpha=.15)
ax[0].legend(frameon=False);save(fig,'figure08_external')
# Absolute ordering is different from the sensitivity contrast. Rebuild every seed/arm/site score.
records=[];matrix_hashes={}
for ds in names:
 f=R/f'analysis/additional_controls/reference/E3_matched_fill_{ds}_short.npz';matrix_hashes[str(f.relative_to(R))]=hashlib.sha256(f.read_bytes()).hexdigest()
 with np.load(f,allow_pickle=False) as z:
  vals=np.sqrt(z['ss'].sum(axis=1)/z['nn'].sum(axis=1));keys=[json.loads(x) for x in z['keys']]
 units=pd.DataFrame([dict(seed=k[0],arm=k[1],site=k[2],nrmse=float(v)) for k,v in zip(keys,vals)])
 for seed,g in units.groupby('seed'):
  v=g.groupby('arm').nrmse.mean();r=dict(dataset=ds,seed=int(seed))
  for arm in ['baseline','recent1h_operational','recent4h_operational']:
   r[arm+'_last']=v['causal:last:'+arm];r[arm+'_mean']=v['causal:mean:'+arm];r[arm+'_difference']=r[arm+'_last']-r[arm+'_mean']
  records.append(r)
df=pd.DataFrame(records);df.to_csv(O/'seed_absolute_ordering.csv',index=False,float_format='%.17g')
t=[r'\begin{table}[!htbp]\centering',r'\caption{Descriptive short-band absolute Last-minus-Mean nRMSE by fitted seed under common one-sided filling. Negative values favor Last. These are equal-site scores, not the recent-minus-previous-day sensitivity contrast; no new tests are added.}\label{tab:seed_ordering}',r'\begin{tabular}{llrrr}\toprule',r'Dataset & Seed & Baseline & Recent 1 h & Recent 4 h \\ \midrule']
for r in records:t.append(f"{names[r['dataset']]} & {r['seed']} & {r['baseline_difference']:+.5f} & {r['recent1h_operational_difference']:+.5f} & {r['recent4h_operational_difference']:+.5f} "+r'\\')
t += [r'\bottomrule\end{tabular}',r'\end{table}'];(O/'tables/seed_ordering.tex').write_text('\n'.join(t)+'\n',encoding='utf-8')
(O/'presentation_provenance.json').write_text(json.dumps(dict(state='rendered_from_existing_results',training=False,new_hypothesis_tests=False,seed_rows=len(records),source_matrix_sha256=matrix_hashes,minimum_plot_font_pt=9,figure_width_inches=6.4),indent=2))
print(df[['dataset','seed','baseline_difference','recent1h_operational_difference','recent4h_operational_difference']].to_string(index=False))
