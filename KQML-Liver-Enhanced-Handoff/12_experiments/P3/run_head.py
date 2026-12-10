import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import numpy as np,pandas as pd,torch,time
from torch import nn
from sklearn.linear_model import Ridge
P=Path(__file__).parent;torch.set_num_threads(1);torch.set_default_dtype(torch.float64)
def bloch(z,w):
 x,y,v=z*0,z*0,z*0+1; c,s=z.cos(),z.sin()
 for a in w[:13]:
  y,v=y*c-v*s,y*s+v*c;x,v=x*a.cos()+v*a.sin(),-x*a.sin()+v*a.cos()
 a=z+w[13];return y*a.sin()+v*a.cos()
class Bloch(nn.Module):
 def __init__(self):super().__init__();self.w=nn.Parameter(torch.rand(14)*2*np.pi-np.pi);self.scale=nn.Parameter(torch.tensor(1.));self.bias=nn.Parameter(torch.tensor(0.))
 def forward(self,z):return self.scale*bloch(z,self.w)+self.bias
# Independent Fourier interpolation check, 64 points, degree 14
rng=np.random.default_rng(56000);checks=[];q=np.arange(64)*2*np.pi/64;zz=rng.uniform(-np.pi,np.pi,257)
def design(z,k):return np.column_stack([np.ones(len(z))]+[f(j*z) for j in range(1,k+1) for f in [np.cos,np.sin]])
for i in range(32):
 w=torch.tensor(rng.uniform(-np.pi,np.pi,14));y=bloch(torch.tensor(q),w).numpy();b=np.linalg.lstsq(design(q,14),y,rcond=None)[0];v=bloch(torch.tensor(zz),w).numpy();err=max(abs(design(zz,14)@b-v));checks.append(dict(trial=i,max_error=err,tail_power=np.sum(abs(np.fft.fft(y)/64)[15:50]**2)))
assert max(x['max_error'] for x in checks)<1e-10;pd.DataFrame(checks).to_csv(P/'fourier_check.csv',index=False)
rows=[];t0=time.time();teacher=torch.tensor(np.random.default_rng(56001).uniform(-np.pi,np.pi,14))
def truth(task,z):
 if task=='low':return .7*np.sin(2*z)+.3*np.cos(5*z)
 if task=='high':return .6*np.sin(12*z)+.4*np.cos(8*z)
 if task=='nonperiodic':return .4*z+abs(z-.3)/2
 return bloch(torch.tensor(z),teacher).numpy()
for seed in range(5):
 rng=np.random.default_rng(57000+seed);v=np.random.default_rng(58000+seed);za=rng.uniform(-np.pi,np.pi,256);noise=rng.normal(0,.1,256);zv=v.uniform(-np.pi,np.pi,1024)
 for n in [64,256]:
  z=za[:n]
  for task in ['low','high','nonperiodic','bloch_teacher']:
   y=truth(task,z)+noise[:n];fv=truth(task,zv)
   for mode in ['linear','fourier7','fourier14','mlp5','bloch']:
    start=time.perf_counter();torch.manual_seed(seed)
    if mode in ['linear','fourier7','fourier14']:
     f=lambda x:x[:,None] if mode=='linear' else design(x,int(mode[7:]))[:,1:];m=Ridge(alpha=.01).fit(f(z),y);pred=m.predict(f(zv));pt=m.predict(f(z));cap=f(z).shape[1]+1
    else:
     m=Bloch() if mode=='bloch' else nn.Sequential(nn.Linear(1,5),nn.Tanh(),nn.Linear(5,1));opt=torch.optim.Adam(m.parameters(),lr=.03);X=torch.tensor(z);Y=torch.tensor(y);forward=lambda x:m(x) if mode=='bloch' else m(x[:,None]).flatten()
     for ep in range(180):
      opt.zero_grad();loss=(forward(X)-Y).square().mean();loss.backward();opt.step()
     with torch.no_grad():pred=forward(torch.tensor(zv)).numpy();pt=forward(X).numpy()
     cap=sum(p.numel() for p in m.parameters())
    rows.append(dict(seed=seed,n=n,task=task,model=mode,parameters=cap,dev_rmse=np.sqrt(np.mean((pred-fv)**2)),train_rmse=np.sqrt(np.mean((pt-y)**2)),seconds=time.perf_counter()-start));assert np.isfinite(pred).all()
   print(seed,n,task,flush=True)
   pd.DataFrame(rows).to_csv(P/'head_metrics.csv',index=False)
pd.DataFrame(rows).groupby(['n','task','model']).mean(numeric_only=True).reset_index().to_csv(P/'head_summary.csv',index=False);print('fits',len(rows),'seconds',time.time()-t0)
