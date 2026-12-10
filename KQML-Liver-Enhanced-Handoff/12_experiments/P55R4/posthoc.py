import numpy as np,pandas as pd
from pathlib import Path
p=Path(__file__).parent;df=pd.read_csv(p/'neural.csv'); s=pd.read_csv(p/'neural_paired.csv'); rows=[]
for reg,a in s.groupby('regime'):
 w=a.pivot(index='seed',columns='method',values=['ranking','MAE']);rng=np.random.default_rng(3404); ix=rng.integers(0,len(w),(10000,len(w)))
 for k,baseline in [('ranking','OR'),('ranking','exp5'),('MAE','exp5')]:
  v=(w[k]['kernel50']-w[k][baseline]).to_numpy(); ci=np.quantile(v[ix].mean(1),[.025,.975]);rows.append([reg,k,baseline,v.mean(),*ci])
pd.DataFrame(rows,columns=['regime','metric','baseline','kernel_minus_baseline','boot_lo','boot_hi']).to_csv(p/'posthoc_paired_ci.csv',index=False)
rows=[]
for (reg,seed),a in df[df.checkpoint>0].groupby(['regime','seed']):
 y=a.gain50.to_numpy(); dy=y[:,None]-y[None,:];mask=np.triu(abs(dy)>1e-12,1)
 for method in ['OR','rank','gain1','exp5','kernel50']:
  v=a[method].to_numpy();dp=v[:,None]-v[None,:];rows.append([reg,seed,method,np.mean((np.sign(dy[mask])*np.sign(dp[mask])+1)/2)])
r=pd.DataFrame(rows,columns=['regime','seed','method','ranking']);r.to_csv(p/'posthoc_trained_only.csv',index=False);print(r.groupby(['regime','method']).ranking.mean());print(pd.read_csv(p/'posthoc_paired_ci.csv').to_string(index=False))
