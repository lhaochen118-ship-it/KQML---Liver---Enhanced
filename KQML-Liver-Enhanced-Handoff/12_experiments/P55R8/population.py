import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np,pandas as pd
from sklearn.datasets import load_diabetes
from statsmodels.datasets import randhie
from pathlib import Path
P=Path(__file__).parent
D=load_diabetes();R=randhie.load_pandas().data
rows=[]
for name,X,y,anchor in [('diabetes',D.data,D.target,2),('randhie',R.drop(columns='mdvis').to_numpy(float),np.log1p(R.mdvis.to_numpy(float)),6)]:
 X=X/X.std(0);y=(y-y.mean())/y.std();d=X.shape[1];m=np.median(X[:,anchor]);X=np.column_stack([np.ones(len(X)),X]);anchor+=1
 def probs(mode):
  if mode in ('same','ucar'):p=np.full(X.shape,.8 if mode=='same' else .45)
  else:
   h=X[:,anchor]>m
   if mode=='mar_minus':h=~h
   p=np.broadcast_to(np.where(h,.75,.15)[:,None],X.shape).copy()
  p[:,0]=p[:,anchor]=1;return p
 def mom(p):
  Z=p*X;G=Z.T@Z/len(X);np.fill_diagonal(G,(p*X**2).mean(0));c=(Z*y[:,None]).mean(0);r=(p*(X!=0)).mean(0);return G,c,r
 S,cS,rS=mom(probs('same'));bs=np.linalg.pinv(S)@cS
 for mode in ('same','ucar','mar_plus','mar_minus'):
  T,cT,rT=mom(probs(mode));a=rT/np.maximum(rS,1e-12);M=np.outer(a,a);np.fill_diagonal(M,a);St=S*M;c=a*cS;b=np.linalg.pinv((St+T)/2)@c;bo=np.linalg.pinv(T)@cT
  def risk(b):return 1-2*b@cT+b@T@b
  rows.append(dict(dataset=name,regime=mode,cross_rel=np.linalg.norm(c[1:]-cT[1:])/np.linalg.norm(cS[1:]),gram_rel=np.linalg.norm(St-T)/np.linalg.norm(T),source_risk=risk(bs),adjusted_risk=risk(b),oracle_risk=risk(bo),gain=risk(bs)-risk(b),excess=risk(b)-risk(bo)))
f=pd.DataFrame(rows);f.to_csv(P/'population.csv',index=False);print(f.to_string(index=False,float_format=lambda x:f'{x:.8g}'))
