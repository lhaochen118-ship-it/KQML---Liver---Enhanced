import torch, numpy as np, pandas as pd, copy, time, hashlib
from torch import nn
from torch.func import functional_call,jacrev
from sklearn.datasets import load_digits
from pathlib import Path
from scipy.stats import rankdata
out=Path(__file__).parent; torch.set_num_threads(1); torch.set_default_dtype(torch.float64)
X,Y=load_digits(return_X_y=True); X=X/16.; Y=(Y>=5)*2.-1.
rows=[]; splits=[]; traj=[]
def model(d): return nn.Sequential(nn.Linear(d,32),nn.ReLU(),nn.Linear(32,32),nn.ReLU(),nn.Linear(32,1))
def loss(m,x,y):return ((m(x).flatten()-y)**2).mean()/2
def evalprobe(m,x,y):
 t=time.perf_counter(); r=m(x).flatten().detach(); r=r-y; l0=float((r*r).mean()/2); g=torch.autograd.grad(loss(m,x,y),m.parameters()); OR=float(sum((a*a).sum() for a in g)/l0); tor=time.perf_counter()-t
 t=time.perf_counter(); ps=dict(m.named_parameters()); jac=jacrev(lambda p: functional_call(m,p,(x,)).flatten())(ps); J=torch.cat([a.reshape(len(x),-1) for a in jac.values()],1).detach().numpy(); K=J@J.T/len(x); lam,U=np.linalg.eigh(K); lam=np.maximum(lam,0); w=(U.T@r.numpy())**2; pred=1-w@((1-.03*lam)**100)/w.sum(); q=lam/lam.sum(); er=np.exp(-np.sum(q[q>0]*np.log(q[q>0]))); tk=time.perf_counter()-t
 c=copy.deepcopy(m); opt=torch.optim.SGD(c.parameters(),lr=.03); gains={}; times={}; t=time.perf_counter()
 for i in range(1,51):
  opt.zero_grad(); loss(c,x,y).backward();opt.step()
  if i in [1,5,10,50]:
   gains[i]=1-float(loss(c,x,y).detach())/l0;times[i]=time.perf_counter()-t
 return dict(L0=l0,OR=OR,rank=er,lambda_max=lam.max(),kernel50=pred,gain1=gains[1],gain5=gains[5],gain10=gains[10],gain50=gains[50],exp1=1-(1-gains[1])**50,exp5=1-(1-gains[5])**10,OR_seconds=tor,kernel_seconds=tk,pilot5_seconds=times[5],rollout50_seconds=times[50])
for regime in ['synthetic','digits']:
 for seed in range(8):
  rng=np.random.default_rng(10000+seed);torch.manual_seed(10000+seed); d=16 if regime=='synthetic' else 64; m=model(d); opt=torch.optim.Adam(m.parameters(),lr=.01)
  if regime=='digits':
   ids=rng.permutation(len(X)); probeids=ids[:64]; trainids=ids[64:64+6*128]; splits.append(dict(regime=regime,seed=seed,probe_ids=' '.join(map(str,probeids)),train_ids=' '.join(map(str,trainids))))
  def task(j):
   if regime=='synthetic':
    n=64 if j==-1 else 128; xx=rng.normal(size=(n,d)); v=rng.normal(size=(d,3))/np.sqrt(d); yy=np.sin(xx@v[:,0])+0.5*(xx@v[:,1])*(xx@v[:,2]);
   else:
    idx=probeids if j==-1 else trainids[j*128:(j+1)*128]; xx=X[idx][:,rng.permutation(d)]; yy=Y[idx]
   return torch.tensor(xx),torch.tensor(yy)
  xp,yp=task(-1)
  for ck in range(7):
   if ck:
    xt,yt=task(ck-1)
    for i in range(100): opt.zero_grad();loss(m,xt,yt).backward();opt.step()
   row=evalprobe(m,xp,yp);rows.append(dict(regime=regime,seed=seed,checkpoint=ck,**row));
  print(regime,seed,flush=True)
df=pd.DataFrame(rows);df.to_csv(out/'neural.csv',index=False);pd.DataFrame(splits).to_csv(out/'neural_splits.csv',index=False)
summary=[]
for (reg,seed),a in df.groupby(['regime','seed']):
 y=a.gain50.to_numpy(); dy=y[:,None]-y[None,:]; mask=np.triu(np.abs(dy)>1e-12,1)
 for method in ['OR','rank','gain1','exp1','exp5','kernel50']:
  p=a[method].to_numpy(); dp=p[:,None]-p[None,:]; score=np.mean((np.sign(dy[mask])*np.sign(dp[mask])+1)/2); mae=np.mean(abs(y-p)) if method in ['exp1','exp5','kernel50'] else np.nan
  summary.append(dict(regime=reg,seed=seed,method=method,ranking=score,MAE=mae))
s=pd.DataFrame(summary);s.to_csv(out/'neural_paired.csv',index=False);s.groupby(['regime','method'])[['ranking','MAE']].agg(['mean','std']).to_csv(out/'neural_summary.csv');print(s.groupby(['regime','method'])[['ranking','MAE']].mean());print(df.groupby('regime')[['OR_seconds','kernel_seconds','pilot5_seconds','rollout50_seconds']].median());print(df.groupby(['regime','checkpoint']).gain50.mean())
