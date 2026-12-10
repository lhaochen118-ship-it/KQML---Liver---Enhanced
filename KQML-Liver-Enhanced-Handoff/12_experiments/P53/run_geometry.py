import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import json,numpy as np,pandas as pd
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA,FactorAnalysis
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GridSearchCV,StratifiedKFold
from sklearn.metrics import roc_auc_score,brier_score_loss,log_loss
O=Path(__file__).resolve().parent;root=O.parents[1];d=pd.read_csv(next((root/'09_datasets/raw').glob('*.csv')));d.Gender=d.Gender.map({'Male':0,'Female':1});d.Sickness=d.Sickness.replace(2,0);cols=d.columns[:-1];spl=pd.read_csv(root/'12_experiments/P1/splits.csv');audit=json.load(open(root/'12_experiments/P1/audit.json'));keys=pd.util.hash_pandas_object(d[cols],index=False);protected=set(keys.loc[audit['holdout']]);rows=[];svrows=[];checks=[];preds=[]
def model(x,y,C=1):return LogisticRegression(C=C,max_iter=3000,tol=1e-11).fit(x,y)
def metrics(seed,method,p,y,ids):
 rows.append(dict(seed=seed,method=method,auc=roc_auc_score(y,p),brier=brier_score_loss(y,p),logloss=log_loss(y,p)));preds.extend(dict(seed=seed,method=method,row=int(i),p=float(v),y=int(t)) for i,v,t in zip(ids,p,y))
for seed in range(42,47):
 s=spl[(spl.seed==seed)&(spl.policy=='include_excluded')];tr=s[s.role=='train'].row.to_numpy();va=s[s.role=='val'].row.to_numpy();assert not (set(keys.loc[tr])|set(keys.loc[va]))&protected;assert not set(keys.loc[tr])&set(keys.loc[va]);y=d.Sickness.loc[tr].to_numpy();v=d.Sickness.loc[va].to_numpy();a=d.loc[tr,cols];b=d.loc[va,cols]
 prep=make_pipeline(IterativeImputer(random_state=42),StandardScaler()).fit(a);A=prep.transform(a);B=prep.transform(b);praw=model(A,y).predict_proba(B)[:,1];metrics(seed,'raw_C1',praw,v,va)
 cv=GridSearchCV(make_pipeline(IterativeImputer(random_state=42),StandardScaler(),LogisticRegression(max_iter=3000,tol=1e-9)),{'logisticregression__C':[.01,.1,1.,10.,100.]},scoring='neg_log_loss',cv=StratifiedKFold(3,shuffle=True,random_state=seed),n_jobs=1).fit(a,y);metrics(seed,'raw_tuned',cv.predict_proba(b)[:,1],v,va)
 ts=[PCA(7,random_state=42).fit(A),FactorAnalysis(7,random_state=42).fit(A),LinearDiscriminantAnalysis(n_components=1).fit(A,y)];T=lambda z:np.concatenate([t.transform(z) for t in ts],1)
 for mode,transform in [('transformed',T),('augmented',lambda z:np.c_[z,T(z)])]:
  zero=transform(np.zeros((1,10)));J=transform(np.eye(10))-zero;U,S,Vt=np.linalg.svd(J,full_matrices=False);assert np.linalg.matrix_rank(J)==10
  az,bz=transform(A),transform(B);assert np.max(abs(az-(A@J+zero)))<1e-8
  p=model(az,y).predict_proba(bz)[:,1];q=model(A@U*S,y).predict_proba(B@U*S)[:,1];w=model(A@U,y).predict_proba(B@U)[:,1]
  for name,vv in [(mode+'_C1',p),(mode+'_metric_equiv',q),(mode+'_whitened',w)]:metrics(seed,name,vv,v,va)
  checks.append(dict(seed=seed,mode=mode,rank=len(S),min_sv=S.min(),max_sv=S.max(),condition=S.max()/S.min(),direct_vs_metric_maxabs=float(np.max(abs(p-q))),whiten_vs_raw_maxabs=float(np.max(abs(w-praw))),direct_vs_raw_maxabs=float(np.max(abs(p-praw))),raw_tuned_C=cv.best_params_['logisticregression__C']))
  svrows.extend(dict(seed=seed,mode=mode,idx=i,sv=s) for i,s in enumerate(S))
 print(seed,checks[-1],flush=True)
df=pd.DataFrame(rows);df.to_csv(O/'geometry_metrics.csv',index=False);df.groupby('method')[['auc','brier','logloss']].agg(['mean','std']).to_csv(O/'geometry_summary.csv');pd.DataFrame(checks).to_csv(O/'geometry_checks.csv',index=False);pd.DataFrame(svrows).to_csv(O/'geometry_singular_values.csv',index=False);pd.DataFrame(preds).to_csv(O/'geometry_predictions.csv',index=False)
