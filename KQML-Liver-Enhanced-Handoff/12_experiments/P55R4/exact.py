import numpy as np, pandas as pd
from scipy.optimize import linprog
from pathlib import Path
out=Path(__file__).parent
rows=[]; weights=[]
for family in ['linear','log']:
 for seed in range(12):
  rng=np.random.default_rng(seed)
  lam=np.r_[.001,np.sort(rng.uniform(.002,.99,22) if family=='linear' else np.exp(rng.uniform(np.log(.002),np.log(.99),22))),1.]
  p=rng.dirichlet(np.ones(len(lam))); C=np.vstack([np.ones(len(lam)),lam,lam**2]); b=C@p
  eta=.8; f=(1-eta*lam)**100
  for name,sgn in [('fast',1),('slow',-1)]:
   sol=linprog(sgn*f,A_eq=C,b_eq=b,bounds=(0,None),method='highs'); assert sol.success
   w=sol.x; y=np.sqrt(w); a=np.sqrt(lam); theta=np.zeros_like(a); l0=.5*np.sum(y*y); OR=np.sum((a*y)**2)/l0
   for t in range(1,101):
    theta-=eta*a*(a*theta-y)
    if t in [1,10,50,100]:
     gain=1-np.sum((a*theta-y)**2)/(2*l0); closed=1-w@((1-eta*lam)**(2*t)); assert abs(gain-closed)<1e-10
     rows.append([family,seed,name,t,OR,l0,gain,closed, np.max(np.abs(C@w-b))])
   for e in [.2,.5,.8]:
    gain=1-w@((1-e*lam)**2); assert gain+1e-10>=e*(1-e)*OR
   for l,wi in zip(lam,w): weights.append([family,seed,name,l,wi])
df=pd.DataFrame(rows,columns=['family','seed','world','horizon','OR','L0','gain','closed','moment_error']);df.to_csv(out/'exact.csv',index=False)
pd.DataFrame(weights,columns=['family','seed','world','eigenvalue','residual_weight']).to_csv(out/'weights.csv',index=False)
piv=df.pivot(index=['family','seed','horizon'],columns='world',values='gain');piv['gap']=piv.fast-piv.slow;piv.to_csv(out/'exact_pairs.csv'); print(piv.groupby(['family','horizon']).gap.agg(['mean','min','max']));print('pass',sum(piv.xs(50,level='horizon').gap>.1),'of 24')
