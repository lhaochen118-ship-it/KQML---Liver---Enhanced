import os
os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import numpy as np, pandas as pd, json, platform, sklearn, statsmodels
from scipy.special import expit
from sklearn.datasets import load_diabetes
from statsmodels.datasets import randhie
from pathlib import Path
P=Path(__file__).parent
D=load_diabetes(); R=randhie.load_pandas().data
real={'diabetes':(D.data,D.target,2),'randhie':(R.drop(columns='mdvis').to_numpy(float),np.log1p(R.mdvis.to_numpy(float)),6)}
def get_data(name,r):
 if name in real:return real[name]
 z=r.binomial(1,.5,10000); x2=z if name=='bern1' else expit(2*z+r.normal(size=len(z)))
 y=(z if name=='bern1' else z-x2)+r.normal(size=len(z));return np.column_stack([z,x2]),y,0
def bias(x): return np.column_stack([np.ones(len(x)),x])
def solve(A,b):return np.linalg.pinv(A,rcond=1e-10)@b
def gram(x):return x.T@x/len(x)
rows=[]; diag=[]; splits=[]
for name in ['bern1','bern2','diabetes','randhie']:
 for seed in range(30):
  r=np.random.default_rng(seed); X,y,anchor=get_data(name,r); n=len(y); idx=r.permutation(n); n4=int(.4*n); n1=int(.1*n); si=idx[:n4]; ti=idx[n4+n1:2*n4+n1]; ei=idx[2*n4+n1:];
  scale=X[si].std(0);scale[scale<1e-12]=1; XX=X/scale; yy=(y-y[si].mean())/y[si].std(); med=np.median(XX[si,anchor]); d=X.shape[1]
  su=r.random((len(si),d)); tu=r.random((len(ti),d)); eu=r.random((len(ei),d)); ru=r.random((len(si),d))
  sp=np.full(d,.8);sp[anchor]=1; xs=XX[si]*(su<sp); ys=yy[si]; Xs=bias(xs); Gs=gram(Xs); cs=Xs.T@ys/len(ys); src=solve(Gs,cs)
  for regime in (['same','ucar'] if name.startswith('bern') else ['same','ucar','mar_plus','mar_minus']):
   def retention(ids):
    if regime in ('same','ucar'): p=np.full((len(ids),d),.8 if regime=='same' else .45)
    else:
     high=XX[ids,anchor]>med
     if regime=='mar_minus': high=~high
     p=np.broadcast_to(np.where(high,.75,.15)[:,None],(len(ids),d)).copy()
    p[:,anchor]=1;return p
   pt=retention(ti);pe=retention(ei);xt=XX[ti]*(tu<pt);xe=XX[ei]*(eu<pe); Xt=bias(xt); Xe=bias(xe); yt=yy[ti]; ye=yy[ei]
   ratio=(xt!=0).mean(0)/np.maximum((xs!=0).mean(0),1e-9); a=np.r_[1,ratio]; mult=np.outer(a,a);np.fill_diagonal(mult,a); Gst=Gs*mult; Gt=gram(Xt); both=(len(si)*Gst+len(ti)*Gt)/(len(si)+len(ti)); c=a*cs; ct=Xt.T@yt/len(yt)
   xr=bias(xs*(ru<np.clip(ratio,0,1))); methods={'source':src,'adj_source':solve(Gst,c),'adj_target':solve(Gt,c),'adj_both':solve(both,c),'remask':solve(gram(xr),xr.T@ys/len(ys)),'target_labeled':solve(Gt,ct),'mean':np.zeros(d+1)}
   for meth,b in methods.items():rows.append(dict(dataset=name,seed=seed,regime=regime,method=meth,nmse=np.mean((Xe@b-ye)**2),n_source=len(si),n_target=len(ti),n_eval=len(ei)))
   diag.append(dict(dataset=name,seed=seed,regime=regime,cross_error=np.linalg.norm(c[1:]-ct[1:])/max(np.linalg.norm(cs[1:]),1e-12),gram_error=np.linalg.norm(Gst-Gt)/np.linalg.norm(Gt),ratio_max=ratio.max(),ratio_min=ratio.min(),cond_both=np.linalg.cond(both),target_retention=pt.mean(),source_retention=sp.mean()))
  splits.append(dict(dataset=name,seed=seed,n=n,source=len(si),target=len(ti),eval=len(ei)))
f=pd.DataFrame(rows);g=pd.DataFrame(diag);f.to_csv(P/'raw.csv',index=False);g.to_csv(P/'diagnostics.csv',index=False);pd.DataFrame(splits).to_csv(P/'splits.csv',index=False)
w=f.pivot(index=['dataset','seed','regime'],columns='method',values='nmse').reset_index();w['gain']=w.source-w.adj_both;w.to_csv(P/'paired.csv',index=False)
summary=w.groupby(['dataset','regime']).mean(numeric_only=True).drop(columns='seed').join(g.groupby(['dataset','regime'])[['cross_error','gram_error','ratio_max','cond_both','target_retention']].mean());
boot=[];r=np.random.default_rng(817)
for (data,reg), grp in w.groupby(['dataset','regime']):
 v=grp.gain.to_numpy(); draws=v[r.integers(len(v),size=(2000,len(v)))].mean(1);boot.append(dict(dataset=data,regime=reg,gain_mean=v.mean(),ci_low=np.quantile(draws,.025),ci_high=np.quantile(draws,.975),improved_seeds=int((v>0).sum())))
pd.DataFrame(boot).to_csv(P/'bootstrap.csv',index=False);summary.to_csv(P/'summary.csv'); print(summary.round(4).to_string()); print(pd.DataFrame(boot).round(4).to_string(index=False));print('rows',len(f),'cells',len(g),'all finite',np.isfinite(f.nmse).all()); (P/'environment.json').write_text(json.dumps(dict(python=platform.python_version(),numpy=np.__version__,sklearn=sklearn.__version__,statsmodels=statsmodels.__version__,pandas=pd.__version__),indent=2))
