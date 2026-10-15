"""Second-pass checks: reference comparison and baseline daily-statistic rebuild."""
from pathlib import Path
import argparse,json
import numpy as np
import pandas as pd
# Same tolerances as this addendum's established CSV verification.
RTOL, ATOL = 1e-11, 1e-12
def compare_json(left, right, path='$'):
 if isinstance(left, dict):
  assert isinstance(right,dict) and left.keys()==right.keys(), (path,'keys')
  for key in left:compare_json(left[key],right[key],path+'.'+key)
 elif isinstance(left,list):
  assert isinstance(right,list) and len(left)==len(right),(path,'length')
  for i,(x,y) in enumerate(zip(left,right)):compare_json(x,y,path+f'[{i}]')
 elif isinstance(left,float):
  assert isinstance(right,(int,float)) and not isinstance(right,bool),(path,'numeric type')
  assert np.isfinite(left) and np.isfinite(right),(path,'nonfinite')
  assert np.isclose(left,right,rtol=RTOL,atol=ATOL),(path,left,right)
 else:
  assert type(left) is type(right) and left==right,(path,left,right)

def main():
 p=argparse.ArgumentParser();p.add_argument('--computed',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent
 ref=here/'reference';assert ref.exists()
 left=json.loads((ref/'parent_interaction.json').read_text());right=json.loads((a.computed/'parent_interaction.json').read_text());compare_json(left,right)
 count=0
 for name in ['parent_interaction_seeds.csv','e3_absolute_metrics.csv','diagnostic_site_seed_effects.csv','pvdaq_site_seed_effects.csv','pvdaq_leave_one_site_out.csv','e3_units_unisolar.csv','e3_units_br_pvgen.csv']:
  x=pd.read_csv(ref/name);y=pd.read_csv(a.computed/name);pd.testing.assert_frame_equal(x,y,rtol=1e-11,atol=1e-12);count+=len(x)
 b=here/'baselines';d=pd.read_parquet(b/'baseline_daily_errors.parquet');expected=pd.read_csv(b/'baseline_site_metrics.csv');actual=[]
 for r in expected.to_dict('records'):
  lo,hi={'15min':(1,1),'short':(1,4),'middle':(5,16),'long':(17,96)}[r['band']];g=d[(d.site==r['site'])&(d.model==r['model'])&d.lead.between(lo,hi)]
  v=float(np.sqrt(g.squared_error.sum()/g['count'].sum())/g.scale.iloc[0]);assert np.isclose(v,r['nrmse'],rtol=1e-12,atol=1e-12);actual.append(r)
 av=pd.DataFrame(actual).groupby(['model','band']).nrmse.mean().reset_index();pd.testing.assert_frame_equal(av,pd.read_csv(b/'baseline_macro.csv'),rtol=1e-12,atol=1e-12)
 # Every reported E3 primary point reconstructs from its absolute arm levels.
 orig=json.loads((here.parent/'readout_study/reference.json').read_text())['diagnostic'];e=pd.read_csv(a.computed/'e3_absolute_metrics.csv')
 for ds in ['unisolar','br_pvgen']:
  for dur in ['1h','4h']:
   g=e[e.dataset==ds].set_index(['readout','intervention']).nrmse
   v=g['last','recent'+dur+'_operational']-g['last','previous_day'+dur+'_operational']-g['mean','recent'+dur+'_operational']+g['mean','previous_day'+dur+'_operational']
   rr=next(r for r in orig if r['stage']=='E3' and r['dataset']==ds and r['band']=='short' and r['block_days']==7 and r['contrast']==f'recent_vs_previous_{dur}_operational_Last_minus_Mean');assert np.isclose(v,rr['effect'],atol=1e-12)
 report=dict(state='passed',parent_rows=6,descriptive_rows_checked=count,baseline_site_band_rows=len(expected),baseline_macro_rows=len(av),e3_original_primary_points_checked=4,training=False,gpu=False)
 (a.computed/'comparison_verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
if __name__=='__main__':main()
