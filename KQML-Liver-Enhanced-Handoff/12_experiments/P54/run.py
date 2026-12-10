import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import itertools as it,time,json
import numpy as np,pandas as pd
from scipy.optimize import linprog
from scipy.stats import hypergeom
from scipy.special import expit,logit
O=Path(__file__).resolve().parent
x=np.array(list(it.product(range(3),repeat=2)));X=np.column_stack([np.ones(9)]+[(x[:,j]==a).astype(int) for j in range(2) for a in [1,2]])
def pairs(X):
 p=np.array(list(it.permutations(range(len(X)),2)));return p,X[p[:,0]]-X[p[:,1]]
def solve(A,c=None):
 if len(A)==0:return None
 r=linprog(np.ones(len(A)) if c is None else c,A_eq=np.vstack([A.T,np.ones(len(A))]),b_eq=np.r_[np.zeros(A.shape[1]),1.],bounds=(0,None),method='highs')
 if r.status==2:return None
 if not r.success:raise RuntimeError(r.message)
 ids=np.flatnonzero(r.x>1e-9);w=r.x[ids];assert np.max(np.abs(A[ids].T@w))<1e-7 and abs(w.sum()-1)<1e-7
 return ids,w
def pv(y,n,P):
 a,b=P.T;v=(n[a]>0)&(n[b]>0);out=np.ones(len(P));out[v]=hypergeom.sf(y[a[v]]-1,n[a[v]]+n[b[v]],y[a[v]]+y[b[v]],n[a[v]]);return out
def holm(p,D):
 ix=np.argsort(p);count=int(np.cumprod(p[ix]<=.05/np.arange(len(p),0,-1)).sum());return solve(D[ix[:count]]) is not None
def split(a,b,na,nb,P,D):
 pa=pv(a,na,P);ok=pa<.5;r=solve(D[ok],1/np.maximum(-np.log(np.maximum(pa[ok],1e-300)),1e-9))
 if r is None:return 1.,0
 ids=np.flatnonzero(ok)[r[0]];return float(pv(b,nb,P)[ids].max()),len(ids)
P,D=pairs(X);groups={}
for i,d in enumerate(D):groups.setdefault(tuple(d),[]).append(i)
B=[]
for i,d in enumerate(D):
 for j in groups.get(tuple(-d),[]):
  if j>i:B.append((i,j,j))
 for j in range(i+1,len(D)):
  for k in groups.get(tuple(-d-D[j]),[]):
   if k>j:B.append((i,j,k))
B=np.array(B);pi={tuple(p):i for i,p in enumerate(P)}
def bankp(p):return min(1.,float(p[B].max(axis=1).min()*len(B)))
def extensions(prefix=()):
 if len(prefix)==9:yield prefix;return
 for v in range(9):
  i,j=divmod(v,3)
  if v not in prefix and (i==0 or v-3 in prefix) and (j==0 or v-1 in prefix):yield from extensions(prefix+(v,))
feas=[]
for o in extensions():
 A=np.diff(X[list(o)],axis=0);r=linprog(np.zeros(X.shape[1]),A_ub=-A,b_ub=-np.ones(8),bounds=[(None,None)]*X.shape[1],method='highs')
 if r.success:feas.append(o)
orders=np.array(sorted(set(tuple(a[i//3]*3+b[i%3] for i in o) for o in feas for a in it.permutations(range(3)) for b in it.permutations(range(3)))))
assert len(orders)==1296
adj=np.array([[pi[(o[i],o[i+1])] for i in range(8)] for o in orders]);allrev=np.array([[pi[(o[i],o[j])] for i,j in it.combinations(range(9),2)] for o in orders]);powers=9**np.arange(9,dtype=np.int64);orderkeys=orders@powers
cyc=np.array([[0,3,4],[1,3.5,8],[6,7,9.]]).ravel()
def grid():
 rng=np.random.default_rng(54001);rows=[]
 for design in ['balanced','unequal_missing']:
  for task in ['null_random','null_ties','null_nearties','cycle','weak_cycle','crossover']:
   for N in [288,1152,4608,18432]:
    for rep in range(30):
     if task=='null_random':z=rng.normal(size=3)[x[:,0]]+rng.normal(size=3)[x[:,1]];p=.03+.94*expit(z)**rng.uniform(.4,3)
     elif task=='null_ties':p=expit(x.sum(axis=1)-2)
     elif task=='null_nearties':p=expit(.03*(x.sum(axis=1)-2)+rng.uniform(-.001,.001)*x[:,0])
     elif task=='cycle':p=.05+.9*cyc/9
     elif task=='weak_cycle':p=.35+.3*cyc/9
     else:p=expit((x[:,0]-1)*(x[:,1]-1)*3)
     if design=='balanced':n=np.full(9,N//9)
     else:
      w=rng.dirichlet(np.full(9,.7));w[rng.integers(9)]=0;w/=w.sum();n=rng.multinomial(N,w)
     na=n//2;nb=n-na;a=rng.binomial(na,p);b=rng.binomial(nb,p);y=a+b;t=time.perf_counter();ps=pv(y,n,P);s1,k1=split(a,b,na,nb,P,D);s2,k2=split(b,a,nb,na,P,D)
     nn=np.floor(n*.2).astype(int);aa=np.array([rng.hypergeometric(yi,ni-yi,mi) if mi else 0 for yi,ni,mi in zip(y,n,nn)]);ss,kk=split(aa,y-aa,nn,n-nn,P,D)
     ap=min(1.,float(8*ps[adj].min(axis=1).max()));fp=min(1.,float(36*ps[allrev].min(axis=1).max()));bp=bankp(ps);post=np.isin(np.argsort(rng.beta(y+.5,n-y+.5,size=(512,9)),axis=1)@powers,orderkeys).mean()
     rows.append(dict(design=design,task=task,N=N,rep=rep,holm=holm(ps,D),cross=min(s1,s2)<=.025,split20=ss<=.05,bank=bp<=.05,union_adj=ap<=.05,union_all=fp<=.05,union_mix=2*min(ap,fp)<=.05,posterior_null=post,posterior_threshold=post<.05,witness_size=k1,seconds=time.perf_counter()-t,counts=';'.join(map(str,y)),ncell=';'.join(map(str,n)),truth=';'.join(map(str,p))))
    print(design,task,N,flush=True)
 df=pd.DataFrame(rows);df.to_csv(O/'grid.csv',index=False);df.groupby(['design','task','N'])[['holm','cross','split20','bank','union_adj','union_all','union_mix','posterior_threshold','seconds']].mean().to_csv(O/'grid_summary.csv');json.dump({'bank_size':len(B),'orders':len(orders),'seed':54001},open(O/'grid_meta.json','w'))
def high():
 rng=np.random.default_rng(54002);rows=[]
 for d in [6,10]:
  C=4 if d==6 else 8
  for task in ['null','cycle_all','cycle_rare']:
   for N in [512,2048,8192]:
    for rep in range(12):
     contexts=np.unique(rng.integers(0,2,(C*8,d-2)),axis=0)[:C];assert len(contexts)==C
     XX=np.column_stack([np.tile(X,(C,1)),np.repeat(contexts,9,axis=0)]);PP,DD=pairs(XX);z=contexts@rng.normal(0,.35,d-2);base=expit(np.tile((x.sum(axis=1)-2)*.8,C)+np.repeat(z,9))
     if task=='cycle_all':p=np.concatenate([expit(logit(.05+.9*cyc/9)+v) for v in z])
     elif task=='cycle_rare':p=base.copy();p[-9:]=.05+.9*cyc/9
     else:p=.03+.94*base**2
     cw=np.ones(C);cw[-1]=.03 if task=='cycle_rare' else 1.;n=rng.multinomial(N,np.repeat(cw/cw.sum()/9,9));na=n//2;nb=n-na;a=rng.binomial(na,p);b=rng.binomial(nb,p);t=time.perf_counter();ps=pv(a+b,n,PP);hh=holm(ps,DD);s1,k1=split(a,b,na,nb,PP,DD);s2,k2=split(b,a,nb,na,PP,DD);slice_p=min(bankp(pv((a+b)[i*9:(i+1)*9],n[i*9:(i+1)*9],P)) for i in range(C))*C
     rows.append(dict(d=d,task=task,N=N,rep=rep,holm=hh,cross=min(s1,s2)<=.025,slice_bank=slice_p<=.05,witness_size=k1,missing_cells=int((n==0).sum()),rank=np.linalg.matrix_rank(XX[n>0]),seconds=time.perf_counter()-t,counts=';'.join(map(str,a+b)),ncell=';'.join(map(str,n)),contexts=json.dumps(contexts.tolist()),truth=';'.join(map(str,p))))
    print('high',d,task,N,flush=True)
 df=pd.DataFrame(rows);df.to_csv(O/'high.csv',index=False);df.groupby(['d','task','N'])[['holm','cross','slice_bank','missing_cells','seconds']].mean().to_csv(O/'high_summary.csv')
if __name__=='__main__':
 import sys
 if 'high' in sys.argv:high()
 else:grid()
