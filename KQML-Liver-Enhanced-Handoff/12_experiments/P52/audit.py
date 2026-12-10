import numpy as np,pandas as pd
from scipy.stats import norm
from pathlib import Path
P=Path(__file__).parent
x=pd.read_csv(P/'round2.csv',keep_default_na=False); affine=x[x.method!='sharp_LP'].copy();keys=['width','n','rep','L']; affine['radius_key']=affine.interval_width.round(12); choice=affine[affine.task=='null'].sort_values(['radius_key','method']).groupby(keys,as_index=False).first()[keys+['method']];g=affine.merge(choice,on=keys+['method']);g['selected_method']=g.method;g['method']='guarded_min_width';g.to_csv(P/'guarded.csv',index=False)
# exact 0/1 knapsack for known two-world discrepancy; no labels
rows=[]
for mix in [0.,.02,.2]:
 for ratio in [1,5]:
  for rep in range(30):
   r=np.random.default_rng(540000+rep);pool=r.normal(size=(512,4));rare=r.random(512)<mix;pool[:,1]=np.where(rare,pool[:,1],.99*pool[:,0]+np.sqrt(1-.99**2)*pool[:,1]);cost=np.where(rare,ratio,1);d=pool[:,0]-pool[:,1];h=np.tanh(pool[:,2])*np.tanh(pool[:,3]);
   def bump(a):
    v=d*d-a*a;g=np.zeros_like(v);g[v>0]=np.exp(-.25/v[v>0]);return g
   for j,a in enumerate([bump(.7)*h,bump(1.1)*h,bump(.7)*h*(d>0)]):
    dp=np.zeros(17)
    for c,v in zip(cost,a*a):dp[c:]=np.maximum(dp[c:],dp[:-c]+v)
    rows.append([mix,ratio,rep,j,dp[-1],norm.cdf(-np.sqrt(dp[-1])/.4)])
pd.DataFrame(rows,columns='mix cost_ratio rep alternative squared_separation bayes_error'.split()).to_csv(P/'oracle_knapsack.csv',index=False)
print(g.groupby('L')[['cover','correct','wrong','interval_width']].mean());print(pd.DataFrame(rows,columns='mix cost_ratio rep alternative squared_separation bayes_error'.split()).groupby(['mix','cost_ratio','alternative']).bayes_error.mean())
