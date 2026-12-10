import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']: os.environ[k]='1'
from pathlib import Path
from fractions import Fraction
import itertools,json
import numpy as np,pandas as pd
from scipy.optimize import linprog, minimize
from scipy.stats import hypergeom,chi2
from scipy.special import expit,xlogy
O=Path(__file__).resolve().parent
rng=np.random.default_rng(53001)
m=3;k=m*m
X=np.array([[1.]+[float(i==a) for a in range(1,m)]+[float(j==b) for b in range(1,m)] for i in range(m) for j in range(m)])
P=np.array(list(itertools.combinations(range(k),2))); D=X[P[:,0]]-X[P[:,1]]
def witness(A, cost=None):
 if len(A)==0:return None
 R=linprog(np.ones(len(A)) if cost is None else cost,A_eq=np.vstack([A.T,np.ones(len(A))]),b_eq=np.r_[np.zeros(X.shape[1]),1.],bounds=(0,None),method='highs')
 if R.status==2:return None
 if not R.success:raise RuntimeError(R.message)
 ids=np.flatnonzero(R.x>1e-9); w=[Fraction(float(R.x[i])).limit_denominator(100000) for i in ids]
 assert sum(w)==1 and all(sum(a*int(b) for a,b in zip(w,A[ids,j]))==0 for j in range(A.shape[1]))
 return ids,w
def ordinal_exact(p):
 d=p.ravel()[P[:,0]]-p.ravel()[P[:,1]]; A=D[np.abs(d)>1e-12]*np.sign(d[np.abs(d)>1e-12])[:,None]; E=D[np.abs(d)<=1e-12]
 if not len(A):return True
 r=linprog(np.zeros(X.shape[1]),A_ub=-A,b_ub=-np.ones(len(A)),A_eq=E if len(E) else None,b_eq=np.zeros(len(E)) if len(E) else None,bounds=[(None,None)]*X.shape[1],method='highs')
 assert r.status in (0,2);return r.success
def pv(a,b,n):return hypergeom.sf(a-1,2*n,a+b,n)
def holm_edges(y,n):
 a,b=y[P[:,0]],y[P[:,1]]; p=np.r_[pv(a,b,n),pv(b,a,n)]; idx=np.argsort(p); s=0
 for i,q in enumerate(p[idx]):
  if q>.05/(len(p)-i):break
  s+=1
 return np.vstack([D,-D])[idx[:s]]
def flip(A):
 if not len(A):return False
 S=set(map(tuple,A));return any(tuple(-a) in S for a in A if np.count_nonzero(a[1:3])==0 or np.count_nonzero(a[3:])==0)
def split_test(y1,y2,n1,n2):
 d=y1[P[:,0]]-y1[P[:,1]]; idx=np.flatnonzero(d!=0); sign=np.sign(d[idx]); A=D[idx]*sign[:,None]
 w=witness(A,1/(np.abs(d[idx])/n1+1e-9)**2)
 if w is None:return 1.,0
 ids,_=w; pairs=P[idx[ids]]; ss=sign[ids]; a=np.where(ss>0,y2[pairs[:,0]],y2[pairs[:,1]]);b=np.where(ss>0,y2[pairs[:,1]],y2[pairs[:,0]])
 return float(np.max(pv(a,b,n2))),len(ids)
def lrt(y,n):
 def fun(b):
  z=X@b;return float(np.sum(n*np.logaddexp(0,z)-y*z)),X.T@(n*expit(z)-y)
 r=minimize(fun,np.zeros(X.shape[1]),jac=True,method='L-BFGS-B',options={'ftol':1e-13,'gtol':1e-7,'maxiter':300})
 p=y/n; sat=-sum(xlogy(y,p)+xlogy(n-y,1-p)); return float(chi2.sf(max(0,2*(r.fun-sat)),k-X.shape[1])),r.success
z=np.array([-1.4,.1,1.8])[:,None]+np.array([-1.1,.2,1.25])[None,:]
cyc=np.array([[0,3,4],[1,3.5,8],[6,7,9.]])
teachers={'logit_add':expit(z),'removable':.04+.92*expit(z)**3,'tie_add':expit(np.arange(3)[:,None]+np.arange(3)[None,:]-2),'crossover':expit(np.array([[-2,0,2],[0,0,0],[2,0,-2]])),'monotone_cycle':.05+.90*cyc/9,'weak_cycle':.35+.30*cyc/9}
truth=[];rows=[]; witness_examples={}
for name,p in teachers.items():
 d=p.ravel()[P[:,0]]-p.ravel()[P[:,1]]; ii=np.flatnonzero(np.abs(d)>1e-12); ss=np.sign(d[ii]); A=D[ii]*ss[:,None]; w=witness(A)
 if w:
  ids,weights=w; witness_examples[name]=[dict(high=int(P[ii[j],0 if ss[j]>0 else 1]),low=int(P[ii[j],1 if ss[j]>0 else 0]),weight=str(v)) for j,v in zip(ids,weights)]
 exact=ordinal_exact(p); logit=np.log(p/(1-p));truth.append(dict(task=name,ordinal_additive=exact,sign_reversal=flip(A),logit_residual=float(np.max(np.abs(logit.ravel()-X@np.linalg.lstsq(X,logit.ravel(),rcond=None)[0]))),p=p.tolist(),monotone_transform_invariance=exact==ordinal_exact(np.sqrt(p))))
 for n in [64,256,1024,4096]:
  for rep in range(80):
   y1=rng.binomial(n//2,p.ravel());y2=rng.binomial(n-n//2,p.ravel());y=y1+y2; A=holm_edges(y,n); W=witness(A);p1,s1=split_test(y1,y2,n//2,n-n//2);p2,s2=split_test(y2,y1,n-n//2,n//2);lp,ok=lrt(y,n)
   rows.append(dict(task=name,n=n,rep=rep,holm_lp=W is not None,holm_signflip=flip(A),split_witness=p1<=.05,cross_witness=min(p1,p2)<=.025,p1=p1,p2=p2,witness_size1=s1,witness_size2=s2,known_logit_lrt=lp<=.05,lrt_p=lp,lrt_ok=ok,counts1=';'.join(map(str,y1)),counts2=';'.join(map(str,y2))))
  print(name,n,flush=True)
pd.DataFrame(rows).to_csv(O/'ordinal_metrics.csv',index=False);pd.DataFrame(rows).groupby(['task','n'])[['holm_lp','holm_signflip','split_witness','cross_witness','known_logit_lrt','lrt_ok']].mean().to_csv(O/'ordinal_summary.csv');json.dump({'truth':truth,'witnesses':witness_examples},open(O/'ordinal_truth.json','w'),indent=2)
