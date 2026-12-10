import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import numpy as np,pandas as pd,itertools,json
from scipy.special import expit
from scipy.interpolate import RegularGridInterpolator
O=Path(__file__).resolve().parent
# Reuse exact definitions without executing simulation body.
exec((O/'run_ordinal.py').read_text().split('z=np.array([-1.4')[0])
def setup(m0):
 global m,k,X,P,D
 m=m0;k=m*m;X=np.array([[1.]+[float(i==a) for a in range(1,m)]+[float(j==b) for b in range(1,m)] for i in range(m) for j in range(m)]);P=np.array(list(itertools.combinations(range(k),2)));D=X[P[:,0]]-X[P[:,1]]
def maximin(y1,y2,n):
 d=y1[P[:,0]]-y1[P[:,1]];idx=np.flatnonzero(d!=0);sg=np.sign(d[idx]);pairs=P[idx];a=np.where(sg>0,y1[pairs[:,0]],y1[pairs[:,1]]);b=np.where(sg>0,y1[pairs[:,1]],y1[pairs[:,0]]);p=pv(a,b,n);sort=np.argsort(p,kind='stable');idx=idx[sort];sg=sg[sort];A=D[idx]*sg[:,None];w=witness(A)
 if w is None:return 1.,0
 lo,hi=1,len(A)
 while lo<hi:
  mid=(lo+hi)//2
  if witness(A[:mid]) is None:lo=mid+1
  else:hi=mid
 ids,_=witness(A[:lo]);pairs=P[idx[ids]];ss=sg[ids];a=np.where(ss>0,y2[pairs[:,0]],y2[pairs[:,1]]);b=np.where(ss>0,y2[pairs[:,1]],y2[pairs[:,0]]);return float(np.max(pv(a,b,n))),len(ids)
# independent synthetic designs, posthoc exploratory. More levels increases possible cancellation constraints.
rng=np.random.default_rng(53003);rows=[]
for m0 in [3,5]:
 setup(m0);g=np.linspace(0,2,m);xx=np.array(list(itertools.product(g,g)));c=RegularGridInterpolator((np.arange(3),np.arange(3)),np.array([[0,3,4],[1,3.5,8],[6,7,9.]]))(xx).reshape(m,m)
 for task,p in [('null_near_tie',.1+.8*expit((g[:,None]+g[None,:]-2)*.07)),('null_nonlinear',.04+.92*expit(1.2*g[:,None]+.7*g[None,:]-1.8)**3),('cycle',.05+.90*c/9),('weak_cycle',.35+.30*c/9)]:
  assert ordinal_exact(p)==task.startswith('null')
  for n in [256,1024,4096]:
   for rep in range(40):
    a=rng.binomial(n//2,p.ravel());b=rng.binomial(n//2,p.ravel());W=witness(holm_edges(a+b,n));p1,s1=split_test(a,b,n//2,n//2);p2,s2=split_test(b,a,n//2,n//2);q1,t1=maximin(a,b,n//2);q2,t2=maximin(b,a,n//2)
    rows.append(dict(m=m,task=task,n=n,rep=rep,holm=W is not None,cross=min(p1,p2)<=.025,maximin=min(q1,q2)<=.025,witness_size1=s1,witness_size2=s2,maximin_size1=t1,maximin_size2=t2,p1=p1,p2=p2,q1=q1,q2=q2,counts1=';'.join(map(str,a)),counts2=';'.join(map(str,b))))
   print(m,task,n,flush=True)
df=pd.DataFrame(rows);df.to_csv(O/'ordinal_extended.csv',index=False);df.groupby(['m','task','n'])[['holm','cross','maximin','maximin_size1']].mean().to_csv(O/'ordinal_extended_summary.csv')
