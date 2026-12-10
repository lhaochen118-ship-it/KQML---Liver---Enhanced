import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
import numpy as np,pandas as pd
from scipy.special import ndtr
from sklearn.linear_model import LinearRegression
from pathlib import Path
P=Path(__file__).parent;rows=[];bounds=[]
# Follow-up after ridge results: reuse exact alias draws, OLS and oracle feature alone. No model selection.
for seed in range(10):
 tr=np.random.default_rng(60000+seed);va=np.random.default_rng(61000+seed);e=tr.normal(size=(1024,2));u=tr.normal(size=(1024,1));noise=tr.normal(0,.25,1024);ev=va.normal(size=(4096,2));uv=va.normal(size=(4096,1))
 for rho in [0,.5,.9,.99,.999]:
  xa=np.sqrt(1-rho)*e+np.sqrt(rho)*u;xv=np.sqrt(1-rho)*ev+np.sqrt(rho)*uv
  for n in [64,256,1024]:
   x=xa[:n];y=x[:,0]*x[:,1]+noise[:n];g=lambda x:np.column_stack([x[:,0]**2,x[:,0]*x[:,1],x[:,1]**2]);a=g(x);delta=a[:,1]-.5*(a[:,0]+a[:,2]);bounds.append(dict(seed=seed,rho=rho,n=n,conditional_bayes_error=ndtr(-np.linalg.norm(delta)/(.5))))
   for mode in ['ols','oracle_pair_only']:
    f=lambda x:g(x) if mode=='ols' else g(x)[:,1:2];m=LinearRegression().fit(f(x),y);pv=m.predict(f(xv));pi=m.predict(f(ev));rows.append(dict(seed=seed,rho=rho,n=n,model=mode,observed_rmse=np.sqrt(np.mean((pv-xv[:,0]*xv[:,1])**2)),independent_rmse=np.sqrt(np.mean((pi-ev[:,0]*ev[:,1])**2)),coef_pair=m.coef_[1] if mode=='ols' else m.coef_[0]))
pd.DataFrame(rows).to_csv(P/'counter_metrics.csv',index=False);pd.DataFrame(bounds).to_csv(P/'conditional_bayes.csv',index=False);print('followup fits',len(rows))
