import numpy as np, pandas as pd, itertools, time, json, hashlib, platform, sklearn
from pathlib import Path
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.datasets import load_digits, load_wine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score
P=Path(__file__).parent; t=time.time()
terms=[a for k in range(1,4) for a in itertools.combinations(range(6),k)]
idx=terms.index((0,1,2)); even=np.array([[0,0,0],[0,1,1],[1,0,1],[1,1,0]]); odd=1-even

def phi(x): return np.column_stack([np.prod(x[:,a],axis=1) for a in terms])
def mask(rng,n,q):
    z=rng.integers(4,size=n); m=np.where((rng.random(n)<q)[:,None],odd[z],even[z]); return np.c_[m,np.ones((n,3),int)]
def reg(x,y,xt):
    model=Ridge(alpha=2).fit(x,y); return model.predict(xt),model.coef_
rows=[]; counts=[]
for n in [256,2048]:
 for seed in range(12):
  rng=np.random.default_rng(31000+seed); X=rng.choice([-1.,1.],(n,6)); T=rng.choice([-1.,1.],(4096,6)); u=rng.random(n); v=rng.random(len(T)); F=phi(T)
  for s in [-1,1]:
   p=.5+.12*X[:,3]+.30*s*np.prod(X[:,:3],axis=1); pt=.5+.12*T[:,3]+.30*s*np.prod(T[:,:3],axis=1); y=(u<p).astype(int); yt=(v<pt).astype(int)
   for q in [0,.05,.25,1]:
    M=mask(np.random.default_rng(50000+seed),n,q); Z=X*M; A=phi(Z); count=(A!=0).sum(0); beta=np.divide(A.T@(y-.5),count,out=np.zeros(len(terms)),where=count>0); full=M.all(1)
    counts.append(dict(n=n,seed=seed,sign=s,q=q,full=int(full.sum()),m1=M[:,0].mean(),m2=M[:,1].mean(),m3=M[:,2].mean(),p12=(M[:,0]*M[:,1]).mean(),p13=(M[:,0]*M[:,2]).mean(),p23=(M[:,1]*M[:,2]).mean()))
    rr,rc=reg(A,y,F); ar,ac=reg(Z,y,T); cr,cc=reg(A[full],y[full],F) if full.sum()>=2 else (np.repeat(y.mean(),len(T)),np.zeros(len(terms)))
    h=HistGradientBoostingClassifier(max_iter=60,max_leaf_nodes=15,random_state=seed).fit(np.c_[Z,M],y)
    preds={'moment':(.5+F@beta,beta[idx]),'poly_ridge':(rr,rc[idx]),'complete_ridge':(cr,cc[idx]),'additive_ridge':(ar,0.),'HGB':(h.predict_proba(np.c_[T,np.ones_like(T)])[:,1],np.nan),'oracle':(pt,.30*s)}
    for method,(p0,b) in preds.items():
     pp=np.clip(p0,0,1); rows.append(dict(n=n,seed=seed,sign=s,q=q,method=method,full=int(full.sum()),coef=b,coef_sq=(b-.30*s)**2,regret=np.mean((pp-pt)**2),brier=np.mean((pp-yt)**2),accuracy=np.mean((pp>=.5)==yt)))
  pd.DataFrame(rows).to_csv(P/'synthetic.csv',index=False); pd.DataFrame(counts).to_csv(P/'mask_counts.csv',index=False)
 print('finished N',n,flush=True)
# exact enumeration of observed laws; pure parity and correlated bits counterexample
from collections import defaultdict
D={}
for correlated in [False,True]:
 for name,masks in [('even',even),('odd',odd)]:
  laws=[]
  for s in [-1,1]:
   law=defaultdict(float)
   for x0 in itertools.product([-1,1],repeat=2 if correlated else 3):
    x=np.array([x0[0],x0[0],x0[1]] if correlated else x0); p=.5+.3*s*np.prod(x)
    for m in masks:
     for y in [0,1]: law[(tuple(m),tuple(x*m),y)]+= (p if y else 1-p)/len(masks)/(2**len(x0))
   laws.append(law)
  tv=.5*sum(abs(laws[0][k]-laws[1][k]) for k in set(laws[0])|set(laws[1])); D[f'{correlated}_{name}']={'TV':tv,'marginal':masks.mean(0).tolist(),'pairs':[(masks[:,i]*masks[:,j]).mean() for i,j in itertools.combinations(range(3),2)],'joint':masks.all(1).mean()}
(P/'exact.json').write_text(json.dumps(D,indent=2))
real=[]; splits=[]
for name,loader in [('digits',load_digits),('wine',load_wine)]:
 data=loader(); X=data.data; y=(data.target>=5).astype(int) if name=='digits' else (data.target==0).astype(int)
 for seed in range(8):
  tr,te=train_test_split(np.arange(len(y)),test_size=.35,stratify=y,random_state=41000+seed); x=X[tr]; xt=X[te]; yy=y[tr]; yt=y[te]; g=np.random.default_rng(42000+seed).permutation(X.shape[1]); group=np.empty(X.shape[1],int)
  for i,ids in enumerate(np.array_split(g,3)): group[ids]=i
  splits.append(dict(dataset=name,seed=seed,train_sha=hashlib.sha256(tr.tobytes()).hexdigest(),test_sha=hashlib.sha256(te.tobytes()).hexdigest(),groups=group.tolist()))
  for q in [0,1]:
   mm=mask(np.random.default_rng(43000+seed),len(tr),q)[:,:3][:,group]; full=mm.all(1); obs=mm.sum(0); mu=np.divide((x*mm).sum(0),obs,out=np.zeros(x.shape[1]),where=obs>0); sd=np.sqrt(np.divide((((x-mu)*mm)**2).sum(0),obs,out=np.ones(x.shape[1]),where=obs>0)); sd=np.where(sd<1e-8,1,sd); z=(x-mu)/sd*mm; zt=(xt-mu)/sd; a=np.c_[z,mm]; at=np.c_[zt,np.ones_like(zt)]; models={'LR':LogisticRegression(max_iter=500),'HGB':HistGradientBoostingClassifier(max_iter=70,max_leaf_nodes=15,random_state=seed),'RF':RandomForestClassifier(n_estimators=48,min_samples_leaf=2,n_jobs=1,random_state=seed)}
   preds={k:model.fit(a,yy).predict_proba(at)[:,1] for k,model in models.items()}
   if full.sum()>=2 and len(np.unique(yy[full]))==2:
    preds['complete_LR']=LogisticRegression(max_iter=500).fit(z[full],yy[full]).predict_proba(zt)[:,1]; preds['complete_RF']=RandomForestClassifier(n_estimators=48,min_samples_leaf=2,random_state=seed).fit(z[full],yy[full]).predict_proba(zt)[:,1]
   preds['full_LR_oracle']=LogisticRegression(max_iter=500).fit(StandardScaler().fit_transform(x),yy).predict_proba(StandardScaler().fit(x).transform(xt))[:,1]
   for method,pp in preds.items(): real.append(dict(dataset=name,seed=seed,q=q,method=method,full=int(full.sum()),observed_rate=mm.mean(),brier=np.mean((pp-yt)**2),accuracy=np.mean((pp>=.5)==yt)))
  pd.DataFrame(real).to_csv(P/'real.csv',index=False)
 print('finished',name,flush=True)
(P/'splits.json').write_text(json.dumps(splits,indent=2)); (P/'meta.json').write_text(json.dumps(dict(seconds=time.time()-t,python=platform.python_version(),sklearn=sklearn.__version__,numpy=np.__version__,synthetic_rows=len(rows),real_rows=len(real)),indent=2)); print('done',flush=True)
