import pathlib, hashlib,json
import numpy as np,pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split,StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier,HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score,balanced_accuracy_score,brier_score_loss,log_loss
P=pathlib.Path(__file__).parent
b=load_breast_cancer(); x=b.data; y=1-b.target # malignant positive
assert len(np.unique(x,axis=0))==len(x)
dev,hold=train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=20261209); assert not set(dev)&set(hold)
rows=[]; preds=[]; splits=[]
for k,(a,v) in enumerate(StratifiedKFold(5,shuffle=True,random_state=2002).split(x[dev],y[dev])):
 a,v=dev[a],dev[v]; assert not(set(a)&set(v) or set(a)&set(hold) or set(v)&set(hold)); splits.extend((k,i,'train') for i in a); splits.extend((k,i,'dev_validation') for i in v)
 for name,m in [('logistic',make_pipeline(StandardScaler(),LogisticRegression(C=1.))),('rf',RandomForestClassifier(n_estimators=100,min_samples_leaf=3,random_state=k,n_jobs=1)),('histgb',HistGradientBoostingClassifier(max_iter=100,max_leaf_nodes=15,random_state=k))]:
  m.fit(x[a],y[a]); p=m.predict_proba(x[v])[:,1]; rows.append(dict(fold=k,model=name,ntrain=len(a),nval=len(v),auc=roc_auc_score(y[v],p),ba=balanced_accuracy_score(y[v],p>=.5),brier=brier_score_loss(y[v],p),logloss=log_loss(y[v],p))); preds.extend((k,name,int(i),int(yy),float(pp)) for i,yy,pp in zip(v,y[v],p))
pd.DataFrame(rows).to_csv(P/'wdbc_metrics.csv',index=False); pd.DataFrame(preds,columns=['fold','model','row','y','p']).to_csv(P/'wdbc_dev_predictions.csv',index=False); pd.DataFrame(splits,columns=['fold','row','role']).to_csv(P/'wdbc_dev_splits.csv',index=False); pd.DataFrame({'row':hold}).to_csv(P/'wdbc_reserved_ids.csv',index=False)
json.dump(dict(source='sklearn.datasets.load_breast_cancer bundled WDBC; UCI #17',rows=len(y),features=x.shape[1],malignant=int(y.sum()),dev=len(dev),reserved=len(hold),exact_duplicate_rows=0,sha_x=hashlib.sha256(x.tobytes()).hexdigest(),sha_y=hashlib.sha256(y.tobytes()).hexdigest(),fits=len(rows),reserved_predictions=0),open(P/'wdbc_meta.json','w'),indent=2)
