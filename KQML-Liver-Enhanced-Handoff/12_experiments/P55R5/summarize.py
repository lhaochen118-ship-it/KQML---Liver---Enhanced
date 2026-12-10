import numpy as np,pandas as pd
from pathlib import Path
p=Path(__file__).parent;d=pd.read_csv(p/'raw.csv'); assert len(d)==64 and not d.isna().any().any(); metrics=[];pairs=[]
for (reg,s),g in d.groupby(['regime','seed']):
 g=g.sort_values('ck');y=g.gain50.values;a=g.iloc[0];b=g.iloc[-1];pairs.append(dict(regime=reg,seed=s,delta_gain=b.gain50-a.gain50,delta_L50=b.L50-a.L50,delta_L0=b.L0-a.L0));idx=np.triu_indices(len(y),1);dy=np.sign((y[:,None]-y)[idx]);
 for m in ['OR','full','stoch','exp1','exp5','exp10','exp20','two','gain5','gain10','gain20']:
  z=g[m].values;rank=np.mean((dy*np.sign((z[:,None]-z)[idx])+1)/2);metrics.append(dict(regime=reg,seed=s,method=m,rank=rank,mae=np.mean(abs(z-y)) if m!='OR' else np.nan))
s=pd.DataFrame(metrics);s.to_csv(p/'paired_metrics.csv',index=False);s.groupby(['regime','method'])[['rank','mae']].mean().to_csv(p/'summary.csv');pp=pd.DataFrame(pairs);pp.to_csv(p/'fresh_pairs.csv',index=False)
print(d.groupby(['regime','ck'])[['gain50','L0','L50','dead','drift5']].mean().to_string());print(pp.groupby('regime').agg(delta_gain=('delta_gain','mean'),gain_worse=('delta_gain',lambda x:sum(x<0)),loss_worse=('delta_L50',lambda x:sum(x>0)),delta_L50=('delta_L50','mean')));print(s.groupby(['regime','method'])[['rank','mae']].mean());print(d.groupby('regime')[['OR_time','full_time','stoch_time','time1','time5','time10','time20','time50']].median());print('finite',np.isfinite(d.select_dtypes('number')).all().all())
