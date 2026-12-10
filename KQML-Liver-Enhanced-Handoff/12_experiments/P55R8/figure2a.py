import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np,pandas as pd
from scipy.special import expit
from pathlib import Path
P=Path(__file__).parent
rows=[]
def bias(x):return np.column_stack([np.ones(len(x)),x])
def g(x):return x.T@x/len(x)
def fit(x,y):return np.linalg.pinv(g(x),rcond=1e-10)@(x.T@y/len(x))
for fam in ['bern1','bern2']:
 for seed in range(100,120):
  rng=np.random.default_rng(seed);z=rng.binomial(1,.5,10000);x2=z if fam=='bern1' else expit(2*z+rng.normal(size=10000));y=(z if fam=='bern1' else z-x2)+rng.normal(size=10000);x=np.column_stack([z,x2]);idx=rng.permutation(len(y));x=x[idx];y=y[idx]; v=y.var();ys=y[:4000];yt=y[5000:9000];ye=y[9000:]
  for eps in np.arange(1,20)/20:
   s=np.array([eps,1-eps]);t=1-s;xs=x[:4000]*(rng.random((4000,2))<s);xt=x[5000:9000]*(rng.random((4000,2))<t);xe=x[9000:]*(rng.random((1000,2))<t);ratio=(xt!=0).mean(0)/np.maximum((xs!=0).mean(0),1e-9);a=np.r_[1,ratio];mul=np.outer(a,a);np.fill_diagonal(mul,a);S,T,E=map(bias,[xs,xt,xe]);G=.5*(g(S)*mul+g(T));c=a*(S.T@ys/len(S));rem=bias(xs*(rng.random(xs.shape)<np.clip(ratio,0,1)));methods={'source':fit(S,ys),'adj_both':np.linalg.pinv(G,rcond=1e-10)@c,'remask':fit(rem,ys),'target_labeled':fit(T,yt)}
   for k,b in methods.items():rows.append(dict(dataset=fam,seed=seed,epsilon=eps,method=k,nmse=np.mean((E@b-ye)**2)/v))
f=pd.DataFrame(rows);f.to_csv(P/'fig2a_raw.csv',index=False);s=f.groupby(['dataset','epsilon','method']).nmse.mean().unstack();s['gain']=s.source-s.adj_both;s['oracle_gap']=s.adj_both-s.target_labeled;s.to_csv(P/'fig2a_summary.csv');print(s.loc[(slice(None),[.05,.1,.25,.5,.75,.9,.95]),:].round(4).to_string());print('rows',len(f),'all finite',np.isfinite(f.nmse).all())
