import copy, time, numpy as np, pandas as pd, torch
from torch import nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from scipy.special import expit,logit
from scipy.optimize import minimize_scalar
from pathlib import Path
torch.set_num_threads(1)
X,Y=load_digits(return_X_y=True); m=np.isin(Y,[3,8]); X=torch.tensor(X[m].reshape(-1,1,8,8)/16,dtype=torch.float32); Y=torch.tensor((Y[m]==8).astype(int)); rows=[]
def model(): return nn.Sequential(nn.Conv2d(1,8,3,padding=1),nn.BatchNorm2d(8),nn.ReLU(),nn.Conv2d(8,12,3,padding=1),nn.BatchNorm2d(12),nn.ReLU(),nn.Flatten(),nn.Linear(12*64,2))
def em(p,pi):
 r=pi
 for _ in range(1000):
  rn=np.clip(expit(logit(p)+logit(r)-logit(pi)).mean(),1e-6,1-1e-6)
  if abs(r-rn)<1e-8: break
  r=rn
 return expit(logit(p)+logit(r)-logit(pi)),r
for seed in range(6):
 torch.manual_seed(800+seed); rng=np.random.default_rng(800+seed)
 tr,te=train_test_split(np.arange(len(Y)),test_size=.4,stratify=Y,random_state=seed); tr,va=train_test_split(tr,test_size=.25,stratify=Y[tr],random_state=seed)
 net=model(); opt=torch.optim.Adam(net.parameters(),lr=.003)
 for epoch in range(30):
  net.train()
  for ix in np.array_split(rng.permutation(tr),int(np.ceil(len(tr)/32))):
   loss=nn.functional.cross_entropy(net(X[ix]),Y[ix]); opt.zero_grad(); loss.backward(); opt.step()
 net.eval()
 with torch.no_grad(): vl=(net(X[va])[:,1]-net(X[va])[:,0]).numpy()
 yy=Y[va].numpy(); T=np.exp(minimize_scalar(lambda t:np.mean(np.logaddexp(0,vl/np.exp(t))-yy*vl/np.exp(t)),bounds=(-2,3),method='bounded').x); pi=Y[tr].float().mean().item()
 for prior in [.5,.8,.95]:
  ypool=rng.random(1024)<prior; ix=np.array([rng.choice(te[Y[te].numpy()==int(y)]) for y in ypool]); yy=Y[ix].numpy(); tx=X[ix]
  with torch.no_grad(): sl=(net(tx)[:,1]-net(tx)[:,0]).numpy()
  p=np.clip(expit(sl/T),1e-6,1-1e-6); ep,ph=em(p,pi)
  preds={'source':p,'em':ep}
  for method in ['norm','tent']:
   n=copy.deepcopy(net); n.train(); n.requires_grad_(False); params=[]
   for bn in n.modules():
    if isinstance(bn,nn.BatchNorm2d):
     bn.track_running_stats=False; bn.running_mean=None; bn.running_var=None
     if method=='tent': bn.requires_grad_(True); params.extend([bn.weight,bn.bias])
   if method=='tent': optimizer=torch.optim.SGD(params,lr=.01)
   out=[]
   for batch in tx.split(32):
    with torch.set_grad_enabled(method=='tent'):
     z=n(batch); out.extend(torch.softmax(z.detach()/T,1)[:,1].numpy());
     if method=='tent':
      loss=-(z.softmax(1)*z.log_softmax(1)).sum(1).mean(); optimizer.zero_grad(); loss.backward(); optimizer.step()
   preds[method]=np.array(out)
  for method,pred in preds.items():
   correct=(pred>=.5)==yy; rows.append(dict(seed=seed,prior=prior,method=method,accuracy=correct.mean(),balanced=(correct[yy==0].mean()+correct[yy==1].mean())/2,brier=np.mean((pred-yy)**2),temperature=T,em_prior=ph,n_positive=yy.sum()))
 print('seed',seed,'done',flush=True)
r=pd.DataFrame(rows); r.to_csv(Path(__file__).with_name('neural.csv'),index=False); print(r.groupby(['prior','method'])[['accuracy','balanced','brier']].mean().to_string())
