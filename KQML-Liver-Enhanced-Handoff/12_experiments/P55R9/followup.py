import numpy as np,pandas as pd,json
from pathlib import Path
P=Path(__file__).resolve().parent; A=.1; gs=[.001,.004,.016,.064,.128,.16]
raw=pd.read_csv(P/'raw.csv'); splits=pd.read_csv(P/'data_splits.csv').set_index('dataset'); sel=pd.read_csv(P/'selected.csv'); met0=pd.read_csv(P/'metrics.csv'); metrics=[]; picks=[]; decomposition=[]; rows=[]
def interval(hist,a,w=60):
 v=np.sort(hist[-w:]); n=len(v); return tuple(v[max(0,min(n-1,int(np.ceil(n*p))-1))] for p in [a/2,1-a/2])
def metricsf(df):
 c=df.cover.to_numpy();return dict(n=len(c),coverage=c.mean(),mincov=np.convolve(c,np.ones(min(30,len(c)))/min(30,len(c)),'valid').min(),score=df.score.mean(),width=df.width.mean(),cross=df.cross.mean())
for (ds,h,fore),group in raw.groupby(['dataset','h','forecaster']):
 # Reconstruct shared forecast residuals from persisted first-screen records. Initial calibration errors not in raw; recompute from same dataset and fixed forecaster.
 import statsmodels.api as sm
 from sklearn.pipeline import make_pipeline
 from sklearn.preprocessing import StandardScaler
 from sklearn.linear_model import Ridge
 if ds=='co2':
  xx=sm.datasets.co2.load_pandas().data.co2.resample('MS').mean(); y=max([v.dropna() for _,v in xx.groupby(xx.isna().cumsum())],key=len).to_numpy()
 elif ds=='elnino':y=sm.datasets.elnino.load_pandas().data.iloc[:,1:].to_numpy().flatten()
 elif ds=='sunspots':y=sm.datasets.sunspots.load_pandas().data.SUNACTIVITY.to_numpy()
 else:y=np.log(sm.datasets.macrodata.load_pandas().data.realgdp.to_numpy())
 fit,val,test,scale=[splits.loc[ds,k] for k in ['fit','val','test','scale']]; fit,val,test=map(int,[fit,val,test]); season=12 if ds in ['co2','elnino'] else (4 if ds=='gdp' else 0)
 O=np.arange(11,len(y)-h); X=np.array([list(y[t-11:t+1])+([np.sin(2*np.pi*t/season),np.cos(2*np.pi*t/season)] if season else []) for t in O]); target=y[O+h]; tr=O+h<fit
 pred=y[O] if fore=='persistence' else make_pipeline(StandardScaler(),Ridge(alpha=1)).fit(X[tr],target[tr]).predict(X)
 e=dict(zip(O,target-pred)); ref=group.query("kind=='static'"); assert np.max(np.abs(ref.error.to_numpy()-np.array([e[t] for t in ref.t])))<1e-8
 init=[e[t] for t in O if t>=fit and t+h<val]; configs=[(f,k,g,60) for f in ['output','project'] for k in ['phase','pooled'] for g in gs]+[('rolling','pooled',a,w) for a in [.05,.1,.15] for w in [30,60]]+[('tracker','pooled',g,60) for g in gs]; result=[]
 for fam,kind,p,w in configs:
  hist=init.copy(); state=np.full(h if kind=='phase' else 1,A); qlo,qhi=interval(hist,A); issued={}; rec=[]
  for t in O[O>=val]:
   old=t-h
   if old>=val:
    l,u=issued[old]; err=float(not(l<=e[old]<=u)); idx=old%h if kind=='phase' else 0
    if fam in ['output','project']:
     state[idx]+=p*(A-err)
     if fam=='project':state[idx]=np.clip(state[idx],.01,.99)
    if fam=='tracker':
     qlo+=p*scale*(A/2-float(e[old]<l)); qhi+=p*scale*(float(e[old]>u)-A/2)
   if old>=val-h and old in e:hist.append(e[old])
   idx=t%h if kind=='phase' else 0; cross=0
   if fam=='tracker':cross=int(qlo>qhi);l,u=sorted([qlo,qhi])
   else:l,u=interval(hist,p if fam=='rolling' else np.clip(state[idx],.01,.99),w)
   issued[t]=(l,u); rec.append(dict(t=t,segment='val' if t+h<test else ('test' if t>=test else 'gap'),cover=int(l<=e[t]<=u),score=(u-l+20*(max(l-e[t],0)+max(e[t]-u,0)))/scale,width=(u-l)/scale,cross=cross,l=l,u=u))
  df=pd.DataFrame(rec); assert np.isfinite(df[['score','width','l','u']]).all().all(); key=dict(dataset=ds,h=h,forecaster=fore,family=fam,kind=kind,param=p,window=w); a=metricsf(df.query("segment=='val'")); b=metricsf(df.query("segment=='test'")); result.append((key,a,b)); metrics.extend([dict(**key,segment='val',**a),dict(**key,segment='test',**b)]); df=df.assign(**key);rows.append(df)
 for label,pool in [('project_pooled',[r for r in result if r[0]['family']=='project' and r[0]['kind']=='pooled']),('output_pooled',[r for r in result if r[0]['family']=='output' and r[0]['kind']=='pooled']),('best_finite',result)]:
  key,a,b=min(pool,key=lambda r:(r[1]['score'],r[0]['param'],r[0]['window']));picks.append(dict(**key,selection=label,val_score=a['score'],**b))
 for fam in ['phase','pooled']:
  pick=sel[(sel.dataset==ds)&(sel.h==h)&(sel.forecaster==fore)&(sel.family==fam)].iloc[0]; d=group[(group.kind==fam)&(group.param==pick.param)&(group.segment=='test')]; full=np.isneginf(d.l)&np.isposinf(d.u); empty=np.isposinf(d.l)&np.isneginf(d.u); lost=(d.raw_cover-d.cover).where(full,0).sum(); gained=(d.cover-d.raw_cover).where(empty,0).sum(); residual=(d.raw_cover.mean()-d.cover.mean())-(lost-gained)/len(d); assert abs(residual)<1e-12; decomposition.append(dict(dataset=ds,h=h,forecaster=fore,family=fam,n=len(d),full=int(full.sum()),empty=int(empty.sum()),lost=int(lost),gained=int(gained),raw=d.raw_cover.mean(),operational=d.cover.mean(),identity_error=residual))
M=pd.DataFrame(metrics);S=pd.DataFrame(picks);D=pd.DataFrame(decomposition);M.to_csv(P/'followup_metrics.csv',index=False);S.to_csv(P/'followup_selected.csv',index=False);D.to_csv(P/'fallback_decomposition.csv',index=False);pd.concat(rows).to_csv(P/'followup_raw.csv',index=False)
base=sel.query('h>1').set_index(['dataset','h','forecaster','family']); out={}
for lab,cmp in [('project_pooled','phase'),('output_pooled','phase'),('best_finite','simple')]:
 d=S[(S.selection==lab)&(S.h>1)].set_index(['dataset','h','forecaster']);b=base.xs(cmp,level='family'); g=1-d.score/b.score; gap=abs(d.coverage-.9)-abs(b.coverage-.9);out[lab]=dict(relative_score_gain=g.mean(),gap_change=gap.mean(),datasets_positive=int((g.groupby(level=0).mean()>0).sum()),coverage=d.coverage.mean(),mincov=d.mincov.mean())
print(json.dumps(out,indent=2));print(D.query('h>1').groupby('family')[['n','full','empty','lost','gained']].sum());print('raw rows',len(pd.concat(rows)),'candidate runs',len(M)//2,'selected',len(S));(P/'followup_summary.json').write_text(json.dumps(out,indent=2))
