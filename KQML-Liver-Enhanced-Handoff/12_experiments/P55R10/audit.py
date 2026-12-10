from pathlib import Path
import pandas as pd, numpy as np, json, re
from scipy.stats import spearmanr
P=Path(__file__).resolve().parent; R=P.parent; root=R.parent
rng=np.random.default_rng(1010); results=[]; raw=[]
def load(r,f): return pd.read_csv(R/f'P55R{r}'/f'{f}.csv')
def emit(r,metric,family,values):
 a=np.asarray(values,float); assert len(a)>1 and np.isfinite(a).all()
 ci=np.quantile(a[rng.integers(len(a),size=(20000,len(a)))].mean(1),[.025,.975]); results.append(dict(round=r,metric=metric,family=family,n_clusters=len(a),mean=a.mean(),lower=ci[0],upper=ci[1],positive=int((a>0).sum())))
 for i,x in enumerate(a): raw.append(dict(round=r,metric=metric,family=family,cluster=i,value=x))
def rank(x,y):
 i=np.triu_indices(len(y),1); return np.mean((1+np.sign((x[:,None]-x)[i])*np.sign((y[:,None]-y)[i]))/2)
for r,fn,k,base,rankbase,ck in [(4,'neural','kernel50','exp5','gain5','checkpoint'),(5,'raw','stoch','exp20','gain20','ck')]:
 d=load(r,fn)
 for fam,g in d.groupby('regime'):
  v=[]; rr=[]; oo=[]; fresh=[]; times=[]
  for s,b in g.groupby('seed'):
   b=b.sort_values(ck); y=b.gain50.to_numpy(); pred=b[k].to_numpy(); v.append(np.mean(abs(b[base]-y)-abs(pred-y))); rr.append(rank(pred,y)-rank(b[rankbase].to_numpy(),y)); oo.append(rank(pred,y)-rank(b.OR.to_numpy(),y)); fresh.append(y[-1]-y[0]);
   if r==5: times.append(np.median(b.stoch_time)/np.median(b.time50))
  emit(r,'MAE improvement vs '+base,fam,v); emit(r,'rank delta vs '+rankbase,fam,rr); emit(r,'rank delta vs OR surrogate',fam,oo)
  if r==5: emit(r,'final minus fresh gain',fam,fresh); emit(r,'runtime ratio stoch/full rollout',fam,times)
d=load(6,'neural').query('prior==.95').pivot(index='seed',columns='method',values='balanced'); emit(6,'TENT minus source BA','digits',d.tent-d.source)
for f,g in load(7,'retrain').groupby('family'):
 d=g.pivot(index='seed',columns='method',values='acc'); emit(7,'covariance minus random accuracy',f,d.covariance-d.random); emit(7,'covariance minus no deletion accuracy',f,d.covariance-d.none)
for (f,reg),g in load(8,'raw').query("regime!='same'").groupby(['dataset','regime']):
 d=g.pivot(index='seed',columns='method',values='nmse'); emit(8,'source minus adjusted nMSE '+reg,f,d.source-d.adj_both)
pd.DataFrame(results).to_csv(P/'paired_audit.csv',index=False); pd.DataFrame(raw).to_csv(P/'paired_clusters.csv',index=False)
# R9 reconstruct from raw metrics, preserving time order and all candidates
keys=['dataset','h','forecaster']; selections=[]; checks=[]
for follow in [False,True]:
 rawname='followup_raw' if follow else 'raw'; metname='followup_metrics' if follow else 'metrics'; selname='followup_selected' if follow else 'selected'; extra=['family','kind','param','window'] if follow else ['kind','param']; key=keys+extra; d=load(9,rawname).query("segment in ['val','test']"); m=load(9,metname); s=load(9,selname); recom=[]
 for k,g in d.groupby(key+['segment'],sort=False):
  g=g.sort_values('t'); c=g.cover.to_numpy(); w=min(30,len(c)); a=dict(zip(key+['segment'],k)); a.update(n=len(c),coverage=c.mean(),mincov=np.convolve(c,np.ones(w)/w,'valid').min(),score=g.score.mean(),width=g.width.mean());
  if follow: a['cross']=g.cross.mean()
  else: a.update(invalid=g.invalid.mean(),rawcov=g.raw_cover.mean())
  recom.append(a)
 m2=pd.DataFrame(recom); q=m.merge(m2,on=key+['segment'],suffixes=('_old','_new'),validate='one_to_one'); assert len(q)==len(m)==len(m2)
 cols=[c for c in m.columns if c not in key+['segment']]; err=max(float(abs(q[c+'_old']-q[c+'_new']).max()) for c in cols); assert err<1e-10
 checks.append(dict(batch=rawname,metric_rows=len(m),max_error=err))
 v=m2.query("segment=='val'").drop(columns='segment'); t=m2.query("segment=='test'").drop(columns='segment'); z=v.merge(t,on=key,suffixes=('_val','_test'),validate='one_to_one')
 for (ds,h,fore),g in z.groupby(keys):
  pools={'project_pooled':g.query("family=='project' and kind=='pooled'"),'output_pooled':g.query("family=='output' and kind=='pooled'"),'best_finite':g} if follow else {'simple':g.query("kind in ['static','rolling']"),'phase':g.query("kind=='phase'"),'pooled':g.query("kind=='pooled'")}
  for lab,b in pools.items():
   # Compare historical choice to raw-derived min; near ties accepted if exact key tied within tolerance
   hist=s[(s.dataset==ds)&(s.h==h)&(s.forecaster==fore)&(s['selection' if follow else 'family']==lab)].iloc[0]; mask=np.ones(len(b),bool)
   for c in extra: mask &= b[c].eq(hist[c]).to_numpy()
   assert mask.sum()==1
   pick=b[mask].iloc[0]; minval=b.score_val.min(); assert abs(pick.score_val-minval)<1e-10; assert abs(pick.score_test-hist.score)<1e-10
   best=b.score_test.min(); rho=spearmanr(b.score_val,b.score_test).statistic; selections.append(dict(batch=rawname,dataset=ds,h=h,forecaster=fore,pool=lab,n_candidates=len(b),validation_min=minval,selected_test=pick.score_test,oracle_test=best,relative_regret=pick.score_test/best-1,selected_test_best=bool(abs(pick.score_test-best)<1e-10),spearman=rho))
S=pd.DataFrame(selections); S.to_csv(P/'selection_audit.csv',index=False); pd.DataFrame(checks).to_csv(P/'metric_reconstruction.csv',index=False)
agg=S.query('h>1').groupby(['pool']).agg(n=('relative_regret','size'),mean_regret=('relative_regret','mean'),median_regret=('relative_regret','median'),max_regret=('relative_regret','max'),test_best=('selected_test_best','sum'),mean_spearman=('spearman','mean')); agg.to_csv(P/'selection_summary.csv')
a=load(9,'selected').query('h>1').set_index(keys+['family']); b=load(9,'followup_selected').query('h>1').set_index(keys+['selection']); gains={lab:1-b.xs(lab,level='selection').score/a.xs(base,level='family').score for lab,base in [('project_pooled','phase'),('output_pooled','phase'),('best_finite','simple')]}; gains['pooled_vs_simple']=1-a.xs('pooled',level='family').score/a.xs('simple',level='family').score
loo=[]
for lab,g in gains.items():
 for omit in ['none']+sorted(g.index.get_level_values('dataset').unique()):
  x=g if omit=='none' else g[g.index.get_level_values('dataset')!=omit]; loo.append(dict(contrast=lab,omitted=omit,mean_gain=x.mean(),positive_datasets=int((x.groupby(level=0).mean()>0).sum())))
pd.DataFrame(loo).to_csv(P/'leave_dataset_out.csv',index=False)
fids=re.findall(r'^(?:\|\s*)?F-(\d+)(?:\s*\||:)',(root/'14_findings/REGISTRY.md').read_text(),re.M); hs=[]
for f in sorted((root/'07_hypotheses').glob('*.tsv')):
 x=pd.read_csv(f,sep='\t');
 if 'ID' in x: hs.extend(x.ID.astype(str).tolist())
seed_text=(root/'07_hypotheses/SEED_HYPOTHESES.md').read_text(); seed_ids=sorted(set(int(i) for i in re.findall(r'\bH-?(\d{3})\b',seed_text)) & set(range(1,11))); print('finding IDs',len(fids),len(set(fids)),'hypothesis TSV IDs',len(hs),len(set(hs)),'seed narrative IDs',seed_ids); assert set(range(1,155)) <= set(map(int,fids)); assert set(range(1,85)) <= set(seed_ids) | {int(s.split('-')[-1]) for s in hs}
print(pd.DataFrame(results).to_string(index=False)); print(pd.DataFrame(checks).to_string(index=False)); print(agg.to_string()); print(pd.DataFrame(loo).to_string(index=False)); print('matched selections',len(S))
