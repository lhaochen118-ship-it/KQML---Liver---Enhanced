import itertools as it, json, hashlib, time, pathlib, platform
import numpy as np, pandas as pd, sklearn, scipy
from scipy.special import expit, ndtr
from scipy.optimize import brentq
from sklearn.preprocessing import SplineTransformer
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.metrics import roc_auc_score, brier_score_loss, balanced_accuracy_score, log_loss
P=pathlib.Path(__file__).parent
TASKS=['null_signal','additive','pair','triple','periodic','nonperiodic','composed','corr_additive','corr_pair']; SIZES=[64,256,1024]; SEEDS=[0,1,2]; D=4; G=9
AX=(np.arange(G)+.5)*2/G-1
GRID=np.stack(np.meshgrid(*([AX]*D),indexing='ij'),-1).reshape(-1,D)
SUB=[s for k in range(D+1) for s in it.combinations(range(D),k)]
def truth(task,x):
 a,b,c,d=x.T; add=.8*a+.6*(b*b-1/3)+.5*np.sin(np.pi*c)
 if task=='null_signal': return np.zeros(len(x))
 if task in ('additive','corr_additive'): return add
 if task in ('pair','corr_pair'): return add+1.5*a*b
 if task=='triple': return add+2.5*a*b*c
 if task=='periodic': return np.sin(3*np.pi*a)+.65*np.cos(2*np.pi*b)
 if task=='nonperiodic': return np.abs(a-.2)+.6*(b>.15)-.5*np.exp(-15*c*c)
 if task=='composed': return np.sin(2*(a+.7*b-.4*c))
 raise ValueError(task)
def sample(task,n,rng):
 if task.startswith('corr_'):
  cov=np.full((D,D),.65); np.fill_diagonal(cov,1)
  return 2*ndtr(rng.multivariate_normal(np.zeros(D),cov,n))-1
 return rng.uniform(-1,1,(n,D))
def anova(y):
 arr=y.reshape([G]*D); terms={}
 for s in SUB:
  axes=tuple(i for i in range(D) if i not in s); m=arr.mean(axis=axes,keepdims=True) if axes else arr.copy()
  terms[s]=m-sum((v for k,v in terms.items() if set(k)<set(s)),start=0.)
 return terms
def score_structure(pred,task):
 t=anova(truth(task,GRID)); p=anova(pred); var={s:float(np.mean(t[s]**2)) for s in SUB}; pv={s:float(np.mean(p[s]**2)) for s in SUB}; err={s:float(np.mean((p[s]-t[s])**2)) for s in SUB}
 threshold=.02; pairs=[s for s in SUB if len(s)==2]; tp=sum(var[s]>threshold and pv[s]>threshold for s in pairs); fp=sum(var[s]<=threshold and pv[s]>threshold for s in pairs); fn=sum(var[s]>threshold and pv[s]<=threshold for s in pairs)
 out={'component_rmse':np.sqrt(sum(err[s] for s in SUB if s)), 'pair_rmse':np.sqrt(sum(err[s] for s in pairs)), 'pair_fp':fp,'pair_tp':tp,'pair_fn':fn,'pair_f1':2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else np.nan,'grid_rmse':float(np.sqrt(np.mean((pred-truth(task,GRID))**2)))}
 for k in range(1,5): out[f'true_order{k}']=sum(var[s] for s in SUB if len(s)==k); out[f'pred_order{k}']=sum(pv[s] for s in SUB if len(s)==k)
 return out,[(str(s),var[s],pv[s],err[s]) for s in SUB]
def features(mode,x,trans=None):
 if mode=='linear': return x,None
 if mode=='fourier_add': return np.column_stack([f(k*np.pi*x) for k in (1,2,3,4) for f in (np.sin,np.cos)]),None
 if trans is None: trans=SplineTransformer(n_knots=5,degree=3,include_bias=False).fit(x)
 z=trans.transform(x); cols=[z]
 if mode=='spline_pair':
  b=z.shape[1]//D
  for i,j in it.combinations(range(D),2): cols.append((z[:,i*b:(i+1)*b,None]*z[:,None,j*b:(j+1)*b]).reshape(len(x),-1))
 return np.column_stack(cols),trans
def sha(x): return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
def main():
 start=time.time(); rows=[]; comp=[]; splits=[]; cls=[]
 for ti,task in enumerate(TASKS):
  tt=anova(truth(task,GRID)); assert np.max(abs(sum(tt.values())-truth(task,GRID).reshape([G]*D)))<1e-10
  for s,v in tt.items():
   for j in s: assert np.max(abs(v.mean(axis=j)))<1e-10
  for n in SIZES:
   for seed in SEEDS:
    tr=np.random.default_rng(10000+100*ti+seed); va=np.random.default_rng(20000+100*ti+seed)
    xall=sample(task,max(SIZES),tr); noise=tr.normal(0,.25,len(xall)); x=xall[:n]; y=truth(task,x)+noise[:n]; xv=sample(task,512,va); fv=truth(task,xv); yv=fv+va.normal(0,.25,len(xv)); assert not set(map(tuple,x))&set(map(tuple,xv)); splits.append((task,n,seed,sha(x),sha(xv),sha(y),sha(yv)))
    for mode in ['linear','spline_add','spline_pair','fourier_add','extra_trees']:
     t0=time.time()
     if mode=='extra_trees':
      m=ExtraTreesRegressor(n_estimators=32,min_samples_leaf=3,random_state=seed,n_jobs=1).fit(x,y); pv=m.predict(xv); pg=m.predict(GRID); cap=sum(t.tree_.node_count for t in m.estimators_)
     else:
      z,trans=features(mode,x); m=Ridge(alpha=1.).fit(z,y); pv=m.predict(features(mode,xv,trans)[0]); pg=m.predict(features(mode,GRID,trans)[0]); cap=z.shape[1]+1
     ss,cc=score_structure(pg,task); rows.append(dict(task=task,n=n,seed=seed,model=mode,rmse_signal=np.sqrt(np.mean((pv-fv)**2)),rmse_noisy=np.sqrt(np.mean((pv-yv)**2)),capacity_proxy=cap,seconds=time.time()-t0,**ss)); comp.extend((task,n,seed,mode,*a) for a in cc)
    print(task,n,seed,flush=True)
 for prev in [.1,.3,.5]:
  b=brentq(lambda b:expit(b+2*GRID[:,0]-GRID[:,1]).mean()-prev,-10,10)
  for n in SIZES:
   for seed in SEEDS:
    tr=np.random.default_rng(30000+seed); va=np.random.default_rng(40000+seed); x=tr.uniform(-1,1,(1024,D)); y=tr.binomial(1,expit(b+2*x[:,0]-x[:,1]))[:n]; x=x[:n]; xv=va.uniform(-1,1,(1024,D)); eta=expit(b+2*xv[:,0]-xv[:,1]); yv=va.binomial(1,eta); assert len(np.unique(y))==2 and len(np.unique(yv))==2
    assert not set(map(tuple,x))&set(map(tuple,xv)); w0=n/(2*(y==0).sum()); w1=n/(2*(y==1).sum())
    for mode in ['unweighted','balanced','balanced_offset']:
     if mode!='balanced_offset': m=LogisticRegression(C=1.,class_weight='balanced' if mode=='balanced' else None).fit(x,y)
     p=expit(m.decision_function(xv)-(np.log(w1/w0) if mode=='balanced_offset' else 0)); cls.append(dict(prevalence=prev,n=n,seed=seed,model=mode,train_positive=int(y.sum()),val_positive=int(yv.sum()),auc=roc_auc_score(yv,p),ba=balanced_accuracy_score(yv,p>=.5),brier=brier_score_loss(yv,p),logloss=log_loss(yv,p),eta_rmse=np.sqrt(np.mean((p-eta)**2))))
 pd.DataFrame(rows).to_csv(P/'regression_metrics.csv',index=False); pd.DataFrame(comp,columns=['task','n','seed','model','subset','truth_energy','pred_energy','mse']).to_csv(P/'component_metrics.csv',index=False); pd.DataFrame(splits,columns=['task','n','seed','train_x_sha','val_x_sha','train_y_sha','val_y_sha']).to_csv(P/'split_hashes.csv',index=False); pd.DataFrame(cls).to_csv(P/'classification_metrics.csv',index=False)
 pd.DataFrame(rows).groupby(['task','n','model']).mean(numeric_only=True).reset_index().to_csv(P/'regression_summary.csv',index=False); pd.DataFrame(cls).groupby(['prevalence','n','model']).mean(numeric_only=True).reset_index().to_csv(P/'classification_summary.csv',index=False)
 pd.DataFrame([(task,str(s),float(np.mean(v*v))) for task in TASKS for s,v in anova(truth(task,GRID)).items()],columns=['task','subset','energy']).to_csv(P/'ground_truth_components.csv',index=False)
 json.dump(dict(regression_fits=len(rows),classification_fits=54,classification_metric_rows=len(cls),components=len(comp),checks=['ANOVA reconstruction and zero marginal means','disjoint train and dev rows','all classification splits have both classes'],protected_test_generated=False,ilpd_accessed=False,elapsed_seconds=time.time()-start,python=platform.python_version(),numpy=np.__version__,sklearn=sklearn.__version__,scipy=scipy.__version__),open(P/'run_meta.json','w'),indent=2)
if __name__=='__main__': main()
