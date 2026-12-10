import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import itertools,json
import numpy as np,pandas as pd
from scipy.optimize import linprog
from scipy.special import xlogy,logsumexp
O=Path(__file__).resolve().parent
m=3;k=9
X=np.array([[1.]+[float(i==a) for a in range(1,m)]+[float(j==b) for b in range(1,m)] for i in range(m) for j in range(m)])
# Grid partial order increasing row/column. Enumerate linear extensions then verify additive order feasibility.
def extensions(prefix=()):
 if len(prefix)==k:yield prefix;return
 S=set(prefix)
 for v in range(k):
  i,j=divmod(v,m)
  if v not in S and (i==0 or v-m in S) and (j==0 or v-1 in S):yield from extensions(prefix+(v,))
base=list(extensions());feas=[]
for o in base:
 D=np.diff(X[list(o)],axis=0);r=linprog(np.zeros(X.shape[1]),A_ub=-D,b_ub=-np.ones(k-1),bounds=[(None,None)]*X.shape[1],method='highs');assert r.status in (0,2)
 if r.success:feas.append(o)
orders=sorted(set(tuple(a[i//m]*m+b[i%m] for i in o) for o in feas for a in itertools.permutations(range(m)) for b in itertools.permutations(range(m))))
orders=np.array(orders);print('base',len(base),'feasible',len(feas),'total',len(orders),flush=True)
# Closed order cones form a conservative relaxation for ties. Every truly additive order with ties admits a strict additive refinement by generic score perturbation.
def bestll(y,n):
 yy=y[orders];q=yy/n;cs=np.c_[np.zeros(len(orders)),np.cumsum(q,axis=1)];fits=[]
 for i in range(k):
  fit=np.full(len(orders),-np.inf)
  for a in range(i+1):
   block=np.min((cs[:,i+1:]-cs[:,a,None])/np.arange(i+1-a,k+1-a),axis=1);fit=np.maximum(fit,block)
  fits.append(fit)
 fit=np.clip(np.stack(fits,axis=1),0,1);assert (np.diff(fit,axis=1)>=-1e-12).all();ll=np.sum(xlogy(yy,fit)+xlogy(n-yy,1-fit),axis=1);return float(ll.max())
def loge(train,test,n1,n2):
 q=(train+.5)/(n1+1);ll=np.sum(xlogy(test,q)+xlogy(n2-test,1-q));return ll-bestll(test,n2)
df=pd.read_csv(O/'ordinal_metrics.csv');out=[]
for r in df.itertuples():
 a=np.fromstring(r.counts1,sep=';',dtype=int);b=np.fromstring(r.counts2,sep=';',dtype=int);e1=loge(a,b,r.n//2,r.n//2);e2=loge(b,a,r.n//2,r.n//2);e=logsumexp([e1,e2])-np.log(2);out.append(dict(task=r.task,n=r.n,rep=r.rep,loge1=e1,loge2=e2,universal_cross=e>=np.log(20),universal_one=e1>=np.log(20)))
d=pd.DataFrame(out);d.to_csv(O/'ordinal_universal.csv',index=False);d.groupby(['task','n'])[['universal_cross','universal_one']].mean().to_csv(O/'ordinal_universal_summary.csv');json.dump(dict(grid_extensions=len(base),strict_additive_extensions=len(feas),all_orders=len(orders),relaxation='closed cones, conservative for ties',seeds='replay of round1, posthoc'),open(O/'ordinal_universal_meta.json','w'),indent=2)
