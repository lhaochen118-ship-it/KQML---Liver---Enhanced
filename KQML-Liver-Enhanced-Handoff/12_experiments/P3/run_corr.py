import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
import sys,itertools as it,time,hashlib
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import ndtr
from sklearn.preprocessing import PolynomialFeatures,SplineTransformer
from sklearn.linear_model import Ridge
from sklearn.ensemble import ExtraTreesRegressor
P=Path(__file__).parent;sys.path.insert(0,str(P.parent/'P2'));import run_p2 as p2
G=p2.G;D=4;grid=p2.GRID;tasks=['additive','pure_pair','pair','composed','pure_triple'];modes=['linear','spline_add','spline_pair','centered_pair','poly2','extra_trees'];rows=[];components=[];splits=[];start=time.time()
def truth(task,x):
 if task=='pure_pair':return 1.5*x[:,0]*x[:,1]
 if task=='pure_triple':return 2.5*x[:,0]*x[:,1]*x[:,2]
 return p2.truth(task,x)
def sha(x):return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
def sample(e,u,rho):return 2*ndtr(np.sqrt(1-rho)*e+np.sqrt(rho)*u)-1
def feat(x,t,mode,mu=None):
 z=t.transform(x);b=z.shape[1]//D
 if mu is not None:z=z-mu
 cols=[z]
 if mode!='spline_add':
  for i,j in it.combinations(range(D),2):cols.append((z[:,i*b:(i+1)*b,None]*z[:,None,j*b:(j+1)*b]).reshape(len(x),-1))
 return np.column_stack(cols)
def anova(y,w):
 arr=y.reshape([G]*D);out={}
 for s in p2.SUB:
  v=arr.copy()
  for a in range(D):
   if a not in s:v=np.sum(v*w.reshape([G if i==a else 1 for i in range(D)]),axis=a,keepdims=True)
  out[s]=v-sum((v0 for s0,v0 in out.items() if set(s0)<set(s)),start=0.)
 return out
def energy(v,w):
 for a in range(D):
  if v.shape[a]==G:v=np.sum(v*w.reshape([G if i==a else 1 for i in range(D)]),axis=a,keepdims=True)
 return float(v.item())
weights={'uniform':np.ones(G)/G,'triangular':(1-abs(p2.AX))/sum(1-abs(p2.AX))}
target={(t,ref):anova(truth(t,grid),w) for t in tasks for ref,w in weights.items()}
for (t,ref),a in target.items():assert np.max(abs(sum(a.values())-truth(t,grid).reshape([G]*D)))<1e-10
for seed in range(5):
 tr=np.random.default_rng(51000+seed);va=np.random.default_rng(52000+seed);e=tr.normal(size=(1024,D));u=tr.normal(size=(1024,1));noise=tr.normal(0,.25,1024);ev=va.normal(size=(1024,D));uv=va.normal(size=(1024,1));xind=sample(ev,uv,0)
 for rho in [0,.5,.9,.99]:
  xa=sample(e,u,rho);xv=sample(ev,uv,rho)
  for n in [64,256,1024]:
   x=xa[:n];assert not set(map(tuple,x))&set(map(tuple,xv));splits.append(dict(seed=seed,rho=rho,n=n,train_sha=sha(x),dev_sha=sha(xv),noise_sha=sha(noise[:n])))
   t=SplineTransformer(n_knots=5,degree=3,include_bias=False).fit(x);mu=t.transform(grid).mean(axis=0);poly=PolynomialFeatures(2,include_bias=False).fit(x);sets=[x,xv,xind,grid];features={m:[feat(q,t,m,mu if m=='centered_pair' else None) for q in sets] for m in ['spline_add','spline_pair','centered_pair']};features['linear']=sets;features['poly2']=[poly.transform(q) for q in sets]
   for task in tasks:
    y=truth(task,x)+noise[:n]
    for mode in modes:
     t0=time.perf_counter()
     if mode=='extra_trees':
      model=ExtraTreesRegressor(n_estimators=32,min_samples_leaf=3,random_state=seed,n_jobs=1).fit(x,y);pv,pi,pg=[model.predict(q) for q in sets[1:]];cap=sum(t.tree_.node_count for t in model.estimators_)
     else:
      f=features[mode];model=Ridge(alpha=1.).fit(f[0],y);pv,pi,pg=[model.predict(q) for q in f[1:]];cap=f[0].shape[1]+1
     assert np.isfinite(pg).all();base=dict(seed=seed,rho=rho,n=n,task=task,model=mode,observed_rmse=np.sqrt(np.mean((pv-truth(task,xv))**2)),independent_rmse=np.sqrt(np.mean((pi-truth(task,xind))**2)),capacity=cap,seconds=time.perf_counter()-t0)
     for ref,w in weights.items():
      a=target[(task,ref)];b=anova(pg,w);assert np.max(abs(sum(b.values())-pg.reshape([G]*D)))<1e-9
      err={s:energy((a[s]-b[s])**2,w) for s in p2.SUB};pe={s:energy(b[s]**2,w) for s in p2.SUB};te={s:energy(a[s]**2,w) for s in p2.SUB};pairs=[s for s in p2.SUB if len(s)==2];fp=sum(pe[s]>.02 and te[s]<=.02 for s in pairs);fn=sum(pe[s]<=.02 and te[s]>.02 for s in pairs);rows.append(base|dict(ref=ref,component_rmse=np.sqrt(sum(err[s] for s in p2.SUB if s)),grid_rmse=np.sqrt(sum(err.values())),pair_rmse=np.sqrt(sum(err[s] for s in pairs)),pair_energy=sum(pe[s] for s in pairs),truth_pair_energy=sum(te[s] for s in pairs),triple_energy=sum(pe[s] for s in p2.SUB if len(s)==3),pair_fp=fp,pair_fn=fn))
      if ref=='uniform':components.extend((seed,rho,n,task,mode,str(s),te[s],pe[s],err[s]) for s in p2.SUB)
   print(seed,rho,n,flush=True)
pd.DataFrame(rows).to_csv(P/'corr_metrics.csv',index=False);pd.DataFrame(rows).groupby(['rho','n','task','model','ref']).mean(numeric_only=True).reset_index().to_csv(P/'corr_summary.csv',index=False);pd.DataFrame(components,columns=['seed','rho','n','task','model','subset','truth_energy','pred_energy','mse']).to_csv(P/'corr_components.csv',index=False);pd.DataFrame(splits).to_csv(P/'corr_splits.csv',index=False);print('fits',len(rows)//2,'seconds',time.time()-start)
