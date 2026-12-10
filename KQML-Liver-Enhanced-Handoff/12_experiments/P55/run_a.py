import numpy as np,pandas as pd,hashlib
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import RidgeClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import balanced_accuracy_score
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.spatial.distance import squareform
rows=[];pred=[]
def go(x,y,tests,seed,world,k,noise):
 d=np.clip(1-np.nan_to_num(np.corrcoef(x,rowvar=False)),0,2);np.fill_diagonal(d,0);lab=fcluster(linkage(squareform(d,checks=False),method='complete'),.03,criterion='distance');g=sorted([np.flatnonzero(lab==i) for i in np.unique(lab)],key=lambda a:a[0]);exact=np.sort(np.unique(x,axis=1,return_index=True)[1]);r=np.random.default_rng(seed)
 for name in ['sqrt','all','dedup','representative','mean','grouped','ridge']:
  if name=='grouped':
   pp=[np.zeros(len(t[0])) for t in tests]
   for j in range(16):
    idx=np.array([r.choice(a) for a in g]);ii=r.integers(len(x),size=len(x));m=DecisionTreeClassifier(max_depth=5,max_features='sqrt',random_state=seed+j).fit(x[ii][:,idx],y[ii]);
    for l,(t,_,_) in enumerate(tests):pp[l]+=m.predict_proba(t[:,idx])[:,1]/16
   pp=[(p>=.5).astype(int) for p in pp]
  else:
   def tr(t):
    if name=='dedup':return t[:,exact]
    if name=='representative':return t[:,[a[0] for a in g]]
    if name=='mean':return np.column_stack([t[:,a].mean(1) for a in g])
    return t
   z=tr(x)
   if name=='ridge':
    sc=StandardScaler().fit(z);m=RidgeClassifier(alpha=len(y)*.1).fit(sc.transform(z),y);pp=[m.predict(sc.transform(tr(t))) for t,_,_ in tests]
   else:
    m=RandomForestClassifier(n_estimators=16,max_depth=5,max_features=1.0 if name=='all' else 'sqrt',random_state=seed,n_jobs=1).fit(z,y);pp=[m.predict(tr(t)) for t,_,_ in tests]
  for (t,yy,env),p in zip(tests,pp):
   rows.append(dict(seed=seed,world=world,k=k,noise=noise,method=name,env=env,ba=balanced_accuracy_score(yy,p),groups=len(g),n=len(yy),split_hash=hashlib.sha256(np.ascontiguousarray(t).tobytes()+yy.tobytes()).hexdigest()));pred.append((seed,world,k,noise,name,env,np.packbits(p.astype(np.uint8)),np.packbits(yy.astype(np.uint8)),len(yy)))
def gen(r,n,agree):
 y=r.integers(2,size=n);s=2*y-1;return np.column_stack([s+r.normal(0,1.2,n),s*np.where(r.random(n)<agree,1,-1)+r.normal(0,.5,n),r.normal(size=(n,8))]),y
def aug(x,r,k,noise):return np.column_stack([x]+[x[:,1]+r.normal(0,noise,len(x)) for _ in range(k-1)])
for i in range(6):
 seed=55000+i;r=np.random.default_rng(seed);x,y=gen(r,600,.95);idt,yi=gen(r,1500,.95);o,yo=gen(r,1500,.05)
 for k in [1,4,16]:
  for noise in ([0] if k==1 else [0,.15]):
   q=np.random.default_rng(seed+1000);go(aug(x,q,k,noise),y,[(aug(idt,q,k,noise),yi,'id'),(aug(o,q,k,noise),yo,'shift')],seed,'shortcut',k,noise)
 r=np.random.default_rng(seed+2000)
 def diff(n):
  a=r.normal(size=n);e=r.normal(size=n);return np.column_stack([a,a+.15*e,r.normal(size=(n,8))]),(e>0).astype(int)
 a,b=diff(600);t,u=diff(1500);go(a,b,[(t,u,'diff')],seed,'difference',1,.15);pd.DataFrame(rows).to_csv('a_metrics.csv',index=False);np.savez_compressed('a_predictions.npz',records=np.array(pred,dtype=object));print('synthetic',i,flush=True)
D=load_digits();x=D.data;y=(D.target>=5).astype(int);x=x[:,np.std(x,axis=0)>0]
for i in range(3):
 seed=57000+i;a,t,b,u=train_test_split(x,y,test_size=.35,random_state=seed,stratify=y);j=np.argmax(np.abs(np.nan_to_num(np.corrcoef(a.T,b)[-1,:-1])));go(a,b,[(t,u,'digits')],seed,'digits',1,0);go(a[:,np.r_[np.arange(a.shape[1]),[j]*3]],b,[(t[:,np.r_[np.arange(t.shape[1]),[j]*3]],u,'digits')],seed,'digits',4,0)
pd.DataFrame(rows).to_csv('a_metrics.csv',index=False);np.savez_compressed('a_predictions.npz',records=np.array(pred,dtype=object));print('rows',len(rows))
