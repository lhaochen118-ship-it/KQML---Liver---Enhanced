import os
os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import torch, numpy as np, pandas as pd, time, copy
from torch import nn
from torch.func import functional_call,jacrev
from sklearn.datasets import load_digits
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import rankdata
out=Path(__file__).parent
torch.set_num_threads(1)
X,Y=load_digits(return_X_y=True); X=(X/16.).astype('float32');Y=(2*(Y>=5)-1).astype('float32')
def model(d): return nn.Sequential(nn.Linear(d,64),nn.ReLU(),nn.Linear(64,64),nn.ReLU(),nn.Linear(64,64),nn.ReLU(),nn.Linear(64,1))
def loss(m,x,y):return ((m(x).flatten()-y)**2).mean()/2
def job(arg):
 reg,seed=arg; rng=np.random.default_rng(51000+seed);torch.manual_seed(51000+seed); d=20 if reg=='teacher' else 64; m=model(d); opt=torch.optim.Adam(m.parameters(),lr=.005)
 if reg=='digits':
  ids=rng.permutation(len(X)); probeids=ids[:128];histids=ids[128:]
 def task(probe=False):
  if reg=='teacher':
   xx=rng.normal(size=(128,d)).astype('float32');v=rng.normal(size=(d,3))/np.sqrt(d);yy=(np.sin(xx@v[:,0])+0.5*(xx@v[:,1])*(xx@v[:,2])).astype('float32')
  else:
   ids=probeids if probe else rng.choice(histids,128,replace=False);xx=X[ids][:,rng.permutation(d)];yy=Y[ids]
  return torch.tensor(xx),torch.tensor(yy)
 xp,yp=task(True); batches=np.random.default_rng(81000+seed).integers(0,128,(50,32)); rows=[]
 for ck in range(121):
  if ck:
   x,y=task()
   for i in range(50):
    idx=rng.integers(0,128,32);opt.zero_grad();loss(m,x[idx],y[idx]).backward();opt.step()
  if ck not in [0,30,60,120]:continue
  r=(m(xp).flatten()-yp).detach();l0=float((r*r).mean()/2)
  t=time.perf_counter();g=torch.autograd.grad(loss(m,xp,yp),m.parameters());orval=float(sum((a*a).sum() for a in g)/l0);ort=time.perf_counter()-t
  t=time.perf_counter();p=dict(m.named_parameters());jac=jacrev(lambda p:functional_call(m,p,(xp,)).flatten())(p);J=torch.cat([a.reshape(128,-1) for a in jac.values()],1).detach().numpy().astype('float64');K=J@J.T;rr=r.numpy().astype('float64');kt=time.perf_counter()-t
  t=time.perf_counter();lam,U=np.linalg.eigh(K/128);w=(U.T@rr)**2;full=1-w@((1-.03*np.maximum(lam,0))**100)/w.sum();fullt=kt+time.perf_counter()-t
  t=time.perf_counter();rk=rr.copy(); k5=None
  for i,idx in enumerate(batches,1):
   rk-=.03*K[:,idx]@rk[idx]/32
   if i==5:k5=rk.copy()
  stoch=1-(rk@rk)/(rr@rr);stocht=kt+time.perf_counter()-t
  c=copy.deepcopy(m);oo=torch.optim.SGD(c.parameters(),lr=.03); gains={};times={};t=time.perf_counter()
  for i,idx in enumerate(batches,1):
   oo.zero_grad();loss(c,xp[idx],yp[idx]).backward();oo.step()
   if i in [1,5,10,20,50]:
    ar=(c(xp).flatten()-yp).detach().numpy();gains[i]=1-float(ar@ar)/(2*128*l0);times[i]=time.perf_counter()-t
    if i==5: drift=float(np.linalg.norm(ar-k5)/np.linalg.norm(rr))
  # 5/10 two-rate asymptote model L(t)/L0 = a+(1-a)q^(t/5), fit q=(s5-s10)/(1-s5)
  s5=1-gains[5];s10=1-gains[10];q=(s5-s10)/max(1-s5,1e-12);q=np.clip(q,0,.99999);a=np.clip((s5-q)/(1-q),0,1);two=1-(a+(1-a)*q**10)
  row=dict(regime=reg,seed=seed,ck=ck,L0=l0,L50=l0*(1-gains[50]),OR=orval,OR_time=ort,full=full,stoch=stoch,full_time=fullt,stoch_time=stocht,drift5=drift,two=two,dead=float((m[5](m[4](m[3](m[2](m[1](m[0](xp))))))==0).all(dim=0).float().mean()))
  for i in gains:row[f'gain{i}']=gains[i];row[f'time{i}']=times[i];row[f'exp{i}']=1-(1-gains[i])**(50/i)
  rows.append(row)
 return rows
if __name__=='__main__':
 import sys
 with ProcessPoolExecutor(max_workers=4) as pool:
  rows=[]
  for a in pool.map(job,[(r,s) for r in ['teacher','digits'] for s in range(8)]):
   rows.extend(a);pd.DataFrame(rows).to_csv(out/'raw.csv',index=False);print(a[0]['regime'],a[0]['seed'],[(x['ck'],round(x['gain50'],3)) for x in a],flush=True)
