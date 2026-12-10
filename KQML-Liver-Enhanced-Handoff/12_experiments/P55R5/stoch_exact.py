import numpy as np,pandas as pd
from pathlib import Path
out=Path(__file__).parent; rows=[]
for j in range(12):
 rng=np.random.default_rng(71299+j); h=np.array([.005+.003*j,.25+.015*j,1.]); eta=.3; A=1-eta*h; theta=np.array([1.,1.,1.]);L0=.5*(h*theta**2).sum(); p=(h[1]-h[0])/(h[2]-h[0]); C=[np.array([0.,1.,0.]),np.array([1-p,0,p])];g2=((h*theta)**2).sum(); n=20000
 for k,c in enumerate(C):
  x=np.tile(theta,(n,1));var=np.zeros(3)
  for t in range(1,101):
   x=x*A-eta*rng.normal(size=x.shape)*np.sqrt(c);var=A**2*var+eta**2*c
   if t in [1,10,50,100]:
    a=.5*np.sum(h*((A**t*theta)**2+var));sim=.5*(x*x*h).sum(1);se=sim.std(ddof=1)/np.sqrt(n);rows.append(dict(pair=j,world=k,step=t,L0=L0,trace=c.sum(),weighted=h@c,strength=g2/L0,reliability=g2/(g2+c.sum()),expected=a,empirical=sim.mean(),se=se,z=(sim.mean()-a)/se))
df=pd.DataFrame(rows);df.to_csv(out/'stoch_exact.csv',index=False);p=df.pivot(index=['pair','step'],columns='world',values='expected');p['gap']=abs(p[1]-p[0]);p['relative_gap']=p.gap/df.groupby(['pair','step']).L0.first();p.to_csv(out/'stoch_pairs.csv');print(p.groupby('step').relative_gap.agg(['min','mean','max']));print('gate',sum(p.xs(100,level='step').relative_gap>.01),'zmax',abs(df.z).max(),'violations',sum(abs(df.z)>4))
