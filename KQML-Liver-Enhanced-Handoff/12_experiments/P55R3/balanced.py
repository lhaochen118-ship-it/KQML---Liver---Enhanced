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
real=[]; splits=[]
for name,loader in [('digits',load_digits),('wine',load_wine)]:
 data=loader(); X=data.data; y=(data.target>=5).astype(int) if name=='digits' else (data.target==0).astype(int)
 for seed in range(8):
  tr,te=train_test_split(np.arange(len(y)),test_size=.35,stratify=y,random_state=41000+seed); tr=tr[:len(tr)//4*4]; x=X[tr]; xt=X[te]; yy=y[tr]; yt=y[te]; g=np.random.default_rng(42000+seed).permutation(X.shape[1]); group=np.empty(X.shape[1],int)
  for i,ids in enumerate(np.array_split(g,3)): group[ids]=i
  splits.append(dict(dataset=name,seed=seed,train_sha=hashlib.sha256(tr.tobytes()).hexdigest(),test_sha=hashlib.sha256(te.tobytes()).hexdigest(),groups=group.tolist()))
  for q in [0,1]:
   mm=np.tile(odd if q else even,(len(tr)//4,1))[np.random.default_rng(43000+seed).permutation(len(tr))][:,group]; full=mm.all(1); obs=mm.sum(0); mu=np.divide((x*mm).sum(0),obs,out=np.zeros(x.shape[1]),where=obs>0); sd=np.sqrt(np.divide((((x-mu)*mm)**2).sum(0),obs,out=np.ones(x.shape[1]),where=obs>0)); sd=np.where(sd<1e-8,1,sd); z=(x-mu)/sd*mm; zt=(xt-mu)/sd; a=np.c_[z,mm]; at=np.c_[zt,np.ones_like(zt)]; models={'LR':LogisticRegression(max_iter=500),'HGB':HistGradientBoostingClassifier(max_iter=70,max_leaf_nodes=15,random_state=seed),'RF':RandomForestClassifier(n_estimators=48,min_samples_leaf=2,n_jobs=1,random_state=seed)}
   preds={k:model.fit(a,yy).predict_proba(at)[:,1] for k,model in models.items()}
   if full.sum()>=2 and len(np.unique(yy[full]))==2:
    preds['complete_LR']=LogisticRegression(max_iter=500).fit(z[full],yy[full]).predict_proba(zt)[:,1]; preds['complete_RF']=RandomForestClassifier(n_estimators=48,min_samples_leaf=2,random_state=seed).fit(z[full],yy[full]).predict_proba(zt)[:,1]
   preds['full_LR_oracle']=LogisticRegression(max_iter=500).fit(StandardScaler().fit_transform(x),yy).predict_proba(StandardScaler().fit(x).transform(xt))[:,1]
   for method,pp in preds.items(): real.append(dict(dataset=name,seed=seed,q=q,method=method,full=int(full.sum()),observed_rate=mm.mean(),brier=np.mean((pp-yt)**2),accuracy=np.mean((pp>=.5)==yt)))
  pd.DataFrame(real).to_csv(P/'real_balanced.csv',index=False)
 print('finished',name,flush=True)
(P/'splits_balanced.json').write_text(json.dumps(splits,indent=2)); print('balanced done',flush=True)
