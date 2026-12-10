import numpy as np, pandas as pd, statsmodels.api as sm, sklearn, platform, json, time
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from pathlib import Path
P=Path(__file__).resolve().parent
alpha=.1; gammas=[.001,.004,.016,.064,.128,.16]
co2=sm.datasets.co2.load_pandas().data.co2.resample('MS').mean(); segments=[g.dropna() for _,g in co2.groupby(co2.isna().cumsum())]; co2part=max(segments,key=len); print('CO2 longest complete segment',co2part.index[0],co2part.index[-1],len(co2part),'of',len(co2)); D={'co2':co2part.to_numpy(), 'elnino':sm.datasets.elnino.load_pandas().data.iloc[:,1:].to_numpy().flatten(), 'sunspots':sm.datasets.sunspots.load_pandas().data.SUNACTIVITY.to_numpy(), 'gdp':np.log(sm.datasets.macrodata.load_pandas().data.realgdp.to_numpy())}
assert all(np.isfinite(y).all() for y in D.values())
rows=[]; metrics=[]; selections=[]; checks=[]; data=[]
def interval(hist,a,w):
 if a<=0:return -np.inf,np.inf
 if a>=1:return np.inf,-np.inf
 s=np.sort(hist[-w:] if w else hist); n=len(s)
 def q(p):return s[max(0,min(n-1,int(np.ceil(n*p))-1))]
 return q(a/2),q(1-a/2)
def score(e,l,u):return u-l+20*(max(l-e,0)+max(e-u,0))
def stream(e,orig,h,val,test,kind,param,scale):
 hist=[e[t] for t in orig if t+h<val]; init=hist.copy(); assert len(hist)>0
 state=np.full(h if kind=='phase' else 1,alpha); counts=np.zeros_like(state); esum=np.zeros_like(state)
 issued={}; rec=[]
 for t in orig[orig>=val]:
  old=t-h
  if old>=val:
   prev=issued[old]; err=float(not(prev[0]<=e[old]<=prev[1])); idx=old%h if kind=='phase' else 0
   if kind in ('phase','pooled'):
    state[idx]+=param*(alpha-err); counts[idx]+=1; esum[idx]+=err
  if old>=val-h and old in e:hist.append(e[old])
  # initial hist contains targets strictly before val, above appends exactly target t
  idx=t%h if kind=='phase' else 0; a=state[idx] if kind in ('phase','pooled') else alpha
  l,u=interval(init if kind=='static' else hist,a,0 if kind=='static' else (int(param) if kind=='rolling' else 60))
  issued[t]=(l,u); valid=np.isfinite(l) and np.isfinite(u) and l<=u
  fl,fu=(l,u) if valid else interval(hist,alpha,60)
  rec.append(dict(t=int(t),target=int(t+h),segment='val' if t+h<test else ('test' if t>=test else 'gap'),a=a,l=l,u=u,raw_cover=int(l<=e[t]<=u),invalid=int(not valid),cover=int(fl<=e[t]<=fu),score=score(e[t],fl,fu)/scale,width=(fu-fl)/scale,error=e[t],fl=fl,fu=fu))
 residual=np.max(np.abs(state-alpha-param*(alpha*counts-esum))) if kind in ('phase','pooled') else 0
 return pd.DataFrame(rec),residual
def met(df):
 c=df.cover.to_numpy(); k=min(30,len(c)); assert len(c)>0
 return dict(n=len(c),coverage=c.mean(),mincov=np.convolve(c,np.ones(k)/k,'valid').min(),score=df.score.mean(),width=df.width.mean(),invalid=df.invalid.mean(),rawcov=df.raw_cover.mean())
for name,y in D.items():
 n=len(y); fit=int(n*.45); val=int(n*.60); test=int(n*.75); scale=np.abs(np.diff(y[:fit])).mean(); season=12 if name in ['co2','elnino'] else (4 if name=='gdp' else 0)
 data.append(dict(dataset=name,n=n,fit=fit,val=val,test=test,scale=scale))
 for h in [1,4,12]:
  orig=np.arange(11,n-h); X=np.array([list(y[t-11:t+1])+([np.sin(2*np.pi*t/season),np.cos(2*np.pi*t/season)] if season else []) for t in orig]); z=y[orig+h]; train=orig+h<fit
  m=make_pipeline(StandardScaler(),Ridge(alpha=1)).fit(X[train],z[train]); preds={'ridge':m.predict(X),'persistence':y[orig]}
  for fore,pred in preds.items():
   e=dict(zip(orig,z-pred)); O=orig[orig>=fit]; candidates=[('static',0),('rolling',30),('rolling',60)]+[(k,g) for k in ['phase','pooled'] for g in gammas]; local={}
   for k,p in candidates:
    df,r=stream(e,O,h,val,test,k,p,scale); checks.append(dict(dataset=name,h=h,forecaster=fore,kind=k,param=p,identity_error=r)); local[k,p]=df
    for seg in ['val','test']:
     a=met(df[df.segment==seg]); metrics.append(dict(dataset=name,h=h,forecaster=fore,kind=k,param=p,segment=seg,**a))
    df.insert(0,'dataset',name);df.insert(1,'h',h);df.insert(2,'forecaster',fore);df.insert(3,'kind',k);df.insert(4,'param',p);rows.append(df)
   if h==1:
    for g in gammas:
     a=local['phase',g]; b=local['pooled',g]; assert np.array_equal(a[['a','l','u','invalid']].to_numpy(),b[['a','l','u','invalid']].to_numpy())
   for fam,cs in [('simple',[x for x in candidates if x[0] in ('static','rolling')]),('phase',[x for x in candidates if x[0]=='phase']),('pooled',[x for x in candidates if x[0]=='pooled'])]:
    pick=min(cs,key=lambda x:(met(local[x].query("segment=='val'"))['score'],x[1])); selections.append(dict(dataset=name,h=h,forecaster=fore,family=fam,kind=pick[0],param=pick[1],**met(local[pick].query("segment=='test'"))))
R=pd.concat(rows,ignore_index=True); M=pd.DataFrame(metrics); S=pd.DataFrame(selections); C=pd.DataFrame(checks); assert C.identity_error.max()<1e-10
R.to_csv(P/'raw.csv',index=False);M.to_csv(P/'metrics.csv',index=False);S.to_csv(P/'selected.csv',index=False);C.to_csv(P/'checks.csv',index=False);pd.DataFrame(data).to_csv(P/'data_splits.csv',index=False)
T=S.query('h>1').pivot(index=['dataset','h','forecaster'],columns='family'); phase=T['mincov']['phase']; pooled=T['mincov']['pooled']; sh=lambda x:np.maximum(0,.9-x); lg=(sh(phase)-sh(pooled))/sh(phase).replace(0,np.nan); sr=T['score']['pooled']/T['score']['phase']-1; br=1-T['score']['pooled']/T['score']['simple']; gap=abs(T['coverage']['pooled']-.9)-abs(T['coverage']['simple']-.9); local=(T['coverage']['phase']>=.85)&(phase<=.70+1e-12); invalid=T['invalid']['phase']>.05
out=dict(rows=len(R),candidate_runs=len(C),selected_runs=len(S),identity_max=float(C.identity_error.max()),local_cases=int(local.sum()),local_datasets=int(local.groupby(level=0).any().sum()),long_cases=len(T),pooled_local_relative_gain=float(lg.mean()),pooled_local_improvement_datasets=int((lg.groupby(level=0).mean()>0).sum()),pooled_score_relative_increase=float(sr.mean()),pooled_simple_score_relative_gain=float(br.mean()),pooled_simple_gain_datasets=int((br.groupby(level=0).mean()>0).sum()),pooled_simple_coverage_gap_change=float(gap.mean()),invalid_cases=int(invalid.sum()),invalid_datasets=int(invalid.groupby(level=0).any().sum()))
(P/'summary.json').write_text(json.dumps(out,indent=2)); (P/'environment.json').write_text(json.dumps(dict(python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,sklearn=sklearn.__version__,statsmodels=sm.__version__),indent=2)); print(json.dumps(out,indent=2));print(S.groupby('family')[['coverage','mincov','score','invalid','rawcov']].mean());print(S.query('h>1').groupby(['dataset','family'])[['coverage','mincov','score','invalid']].mean().to_string())
