"""Independent scientific-name-to-coefficient checks, not producer self-consistency."""
import json
from pathlib import Path
import numpy as np

def coefficients(stage,name,keys):
    sites={k[2] for k in keys};seeds={k[0] for k in keys};assert seeds=={42,2024,7,123,3407}
    scale=1/(5*len(sites))
    if stage.startswith('Norm_parent_'):
        co={'norm:last':1,'norm:mean':-1}
        if name=='normalization_interaction':co.update({'raw:last':-1,'raw:mean':1})
        else:assert name=='normalized_Last_minus_Mean'
    else:
        assert stage=='E3_matched_fill'
        if name.startswith('fill_rule_interaction_'):
            duration=name.removeprefix('fill_rule_interaction_');mode='operational';interaction=True
        else:
            assert name.startswith('matched_fill_');parts=name.removeprefix('matched_fill_').split('_',1);duration,mode=parts;interaction=False
        assert duration in ('1h','4h') and mode in ('operational','fixed_stats','stats_only')
        co={f'causal:last:recent{duration}_{mode}':1,f'causal:last:previous_day{duration}_{mode}':-1,f'causal:mean:recent{duration}_{mode}':-1,f'causal:mean:previous_day{duration}_{mode}':1}
        if interaction:
            co.update({f'legacy:last:recent{duration}_{mode}':-1,f'legacy:last:previous_day{duration}_{mode}':1,f'legacy:mean:recent{duration}_{mode}':1,f'legacy:mean:previous_day{duration}_{mode}':-1})
    assert set(co).issubset({k[1] for k in keys})
    return np.array([co.get(k[1],0)*scale for k in keys])

def check(folder,raise_error=True):
    issues=[];columns=0
    for rec in json.loads((Path(folder)/'matrices.json').read_text()):
        z=np.load(Path(folder)/rec['matrix']);keys=[json.loads(k) for k in z['keys']]
        for j,name in enumerate(z['names']):
            expected=coefficients(rec['stage'],str(name),keys);columns+=1
            if not np.array_equal(expected,z['coeff'][:,j]):issues.append(dict(matrix=rec['matrix'],contrast=str(name),stage=rec['stage']))
    if raise_error:assert not issues,issues
    return dict(state='passed' if not issues else 'rejected',columns_checked=columns,issues=issues)
