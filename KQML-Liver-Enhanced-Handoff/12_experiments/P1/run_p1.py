import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
import json,hashlib,copy,platform
from pathlib import Path
import numpy as np,pandas as pd,torch,sklearn
from torch import nn
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA,FactorAnalysis
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import *
root=Path(__file__).resolve().parents[2];out=Path(__file__).resolve().parent;torch.set_num_threads(1)
d=pd.read_csv(next((root/'09_datasets/raw').glob('*.csv')));d.Gender=d.Gender.map({'Male':0,'Female':1});d.Sickness=d.Sickness.replace(2,0)
cols=list(d.columns[:-1]);drop=[134,102,496,367,33,34,474,417,493,105,106,413,414,145,36,532,182,411]
legacy=d.drop(drop).drop_duplicates();full=d.drop_duplicates();keys=pd.util.hash_pandas_object(d[cols],index=False);assert d.groupby(cols,dropna=False).Sickness.nunique().max()==1
ld,hold=train_test_split(legacy,test_size=.2,stratify=legacy.Sickness,random_state=42);hk=set(keys.loc[hold.index]);extras=full.loc[~keys.loc[full.index].isin(hk|set(keys.loc[ld.index]))]
json.dump(dict(raw=len(d),dedup=len(full),legacy=len(legacy),holdout=hold.index.tolist(),legacy_dev=len(ld),extras=extras.index.tolist(),extra_labels=extras.Sickness.value_counts().to_dict(),conflict_groups=0,versions=dict(python=platform.python_version(),torch=torch.__version__,sklearn=sklearn.__version__)),open(out/'audit.json','w'),indent=2)
def rx(r,a):
 x,y,z=r;return x,y*a.cos()-z*a.sin(),y*a.sin()+z*a.cos()
def ry(r,a):
 x,y,z=r;return x*a.cos()+z*a.sin(),y,-x*a.sin()+z*a.cos()
def bloch(z,w,merge=False):
 r=(z*0,z*0,z*0+1)
 for a in w[:13]:r=ry(rx(r,z),a)
 return rx(r,z+w[13]+w[14])[2] if merge else rx(rx(rx(r,z),w[13]),w[14])[2]
def state(z,w):
 a=torch.ones_like(z,dtype=torch.complex128);b=torch.zeros_like(a)
 def X(a,b,t):return (t/2).cos()*a-1j*(t/2).sin()*b,-1j*(t/2).sin()*a+(t/2).cos()*b
 def Y(a,b,t):return (t/2).cos()*a-(t/2).sin()*b,(t/2).sin()*a+(t/2).cos()*b
 for t in w[:13]:a,b=X(a,b,z);a,b=Y(a,b,t)
 for t in [z,w[13],w[14]]:a,b=X(a,b,t)
 return a.abs().square()-b.abs().square()
torch.manual_seed(710);err=[]
for i in range(32):
 z=(torch.randn((),dtype=torch.float64)*5).requires_grad_();w=(torch.randn(15,dtype=torch.float64)*3).requires_grad_();a=state(z,w);b=bloch(z,w);c=bloch(z,w,True);ga=torch.cat([g.flatten() for g in torch.autograd.grad(a,(z,w))]);gb=torch.cat([g.flatten() for g in torch.autograd.grad(b,(z,w))]);gc=torch.cat([g.flatten() for g in torch.autograd.grad(c,(z,w))]);err.append([float((a-b).abs().detach()),float((ga-gb).abs().max()),float((b-c).abs().detach()),float((gb-gc).abs().max()),float((gb[-1]-gb[-2]).abs())])
e=np.array(err);pd.DataFrame(e,columns=['forward','gradient','merged_forward','merged_gradient','last_grad_difference']).to_csv(out/'circuit_errors.csv',index=False);assert e.max()<1e-8;print('CIRCUIT MAX',e.max(0),flush=True)
p=torch.tensor([.2,.8,.4],dtype=torch.float64,requires_grad=True);y=torch.tensor([0.,1.,0.]);w=torch.tensor([1.85,.15,1.85]);l=-.3*(1-p)*y*p.log()-.7*p*(1-y)*(1-p).log();old=l.mean()*w.mean();new=(l*w).mean();g0=torch.autograd.grad(old,p,retain_graph=True)[0];g1=torch.autograd.grad(new,p)[0];json.dump(dict(old_loss=old.item(),correct_loss=new.item(),old_grad=g0.tolist(),correct_grad=g1.tolist(),covariance=((l-l.mean())*(w-w.mean())).mean().item()),open(out/'loss_check.json','w'),indent=2)
results=[];preds=[];logs=[];splits=[]
def metrics(y,p):
 h=p>=.5;tn,fp,fn,tp=confusion_matrix(y,h,labels=[0,1]).ravel();return dict(acc=accuracy_score(y,h),ba=balanced_accuracy_score(y,h),auc=roc_auc_score(y,p),ap=average_precision_score(y,p),brier=brier_score_loss(y,p),specificity=tn/(tn+fp),sensitivity=tp/(tp+fn),f1=f1_score(y,h),mcc=matthews_corrcoef(y,h))
def record(seed,policy,method,checkpoint,epoch,va,p):
 y=va.Sickness.to_numpy();p=np.asarray(p).ravel();meta=dict(seed=seed,policy=policy,method=method,checkpoint=checkpoint,epoch=epoch);results.append(meta|metrics(y,p));preds.extend([meta|dict(row=int(i),y=int(t),p=float(q)) for i,t,q in zip(va.index,y,p)])
def features(tr,va):
 im=IterativeImputer(random_state=42).fit(tr[cols]);sc=StandardScaler().fit(im.transform(tr[cols]));a,b=[sc.transform(im.transform(x[cols])) for x in (tr,va)];ts=[PCA(7,random_state=42).fit(a),FactorAnalysis(7,random_state=42).fit(a),LinearDiscriminantAnalysis(n_components=1).fit(a,tr.Sickness)];f=lambda x:torch.tensor(np.concatenate([t.transform(x) for t in ts],1),dtype=torch.float32);A,B=f(a),f(b);return a,b,A*A.cos()*(.502*np.pi),B*B.cos()*(.502*np.pi)
def loss(p,y,w,correct):
 p=p.clamp(1e-7,1-1e-7);l=-.3*(1-p)*y*p.log()-.7*p*(1-y)*(1-p).log();return (l*w).mean() if correct else l.mean()*w.mean()
for seed in [42,43,44,45,46]:
 tr0,va=train_test_split(ld,test_size=.25,stratify=ld.Sickness,random_state=seed);record(seed,'common','always_positive','fixed',0,va,np.ones(len(va)))
 for policy,tr in [('legacy_rows',tr0),('include_excluded',pd.concat([tr0,extras]))]:
  assert not set(keys.loc[tr.index])&set(keys.loc[va.index]);assert not set(keys.loc[tr.index])&hk;assert not set(keys.loc[va.index])&hk
  splits.extend([dict(seed=seed,policy=policy,role=role,row=int(i)) for role,x in [('train',tr),('val',va)] for i in x.index]);a,b,A,B=features(tr,va)
  if policy=='include_excluded':
   for name,m in [('logistic_raw',LogisticRegression(C=1,max_iter=1000)),('rf_raw',RandomForestClassifier(n_estimators=200,min_samples_leaf=5,random_state=seed,n_jobs=1))]:m.fit(a,tr.Sickness);record(seed,policy,name,'fixed',0,va,m.predict_proba(b)[:,1])
  Y=torch.tensor(tr.Sickness.to_numpy(),dtype=torch.float32);V=torch.tensor(va.Sickness.to_numpy(),dtype=torch.float32);n=np.bincount(tr.Sickness);w=(.01/(1-.99**n))**4.5;w=torch.tensor(w/w.mean(),dtype=torch.float32);W=w[Y.long()];WV=w[V.long()]
  for correct in (False,True):
   name='mlp_correct_weight' if correct else 'mlp_legacy_weight';torch.manual_seed(seed);m=nn.Sequential(nn.Linear(15,16),nn.ReLU(),nn.Linear(16,8),nn.ReLU(),nn.Linear(8,1),nn.Sigmoid());opt=torch.optim.Adam(m.parameters(),lr=.001);rng=torch.Generator().manual_seed(seed);best=float('inf')
   for epoch in range(1,224):
    train=0.
    for ids in torch.randperm(len(A),generator=rng).split(32):
     opt.zero_grad();l=loss(m(A[ids]).flatten(),Y[ids],W[ids],correct);l.backward();opt.step();train+=l.item()*len(ids)
    with torch.no_grad():
     p=m(B).flatten();v=sum(loss(p[i:i+32],V[i:i+32],WV[i:i+32],correct).item()*len(p[i:i+32]) for i in range(0,len(p),32))/len(p)
     if v<best:best=v;best_p=p.numpy().copy();best_epoch=epoch;best_state=copy.deepcopy(m.state_dict())
    logs.append(dict(seed=seed,policy=policy,method=name,epoch=epoch,train_loss=train/len(A),val_loss=v))
   record(seed,policy,name,'last',223,va,p.numpy());m.load_state_dict(best_state);record(seed,policy,name,'best',best_epoch,va,best_p);print(seed,policy,name,'best epoch',best_epoch,flush=True)
   for arr,f in [(results,'metrics.csv'),(preds,'predictions.csv'),(logs,'epochs.csv'),(splits,'splits.csv')]:pd.DataFrame(arr).to_csv(out/f,index=False)
r=pd.DataFrame(results);s=r.groupby(['policy','method','checkpoint'])[['acc','ba','auc','ap','brier','specificity','sensitivity','f1','mcc']].agg(['mean','std']);s.to_csv(out/'summary.csv');print(s.to_string(),flush=True)
