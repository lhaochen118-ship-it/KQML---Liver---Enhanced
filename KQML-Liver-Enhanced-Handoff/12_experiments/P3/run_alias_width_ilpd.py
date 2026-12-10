import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import json,numpy as np,pandas as pd,sklearn,platform
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.linear_model import Ridge,LogisticRegression
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
from sklearn.decomposition import PCA,FactorAnalysis
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import roc_auc_score,brier_score_loss,balanced_accuracy_score,log_loss
P=Path(__file__).parent;root=P.parents[1];rows=[];alias=[];sigma=.25
# Pair versus additive alias, exact Gaussian moment and KL
rng=np.random.default_rng(59000);e=rng.normal(size=(200000,2));u=rng.normal(size=(200000,1))
for rho in [0,.5,.9,.95,.99,.999,1.]:
 x=np.sqrt(1-rho)*e+np.sqrt(rho)*u;diff=x[:,0]*x[:,1]-.5*(x[:,0]**2+x[:,1]**2);theory=3*(1-rho)**2;emp=float(np.mean(diff**2));assert abs(emp-theory)<.03*max(theory,1e-15)
 for n in [64,256,1024]:
  kl=n*theory/(2*sigma**2);alias.append(dict(rho=rho,n=n,expected_squared_gap=theory,mc_squared_gap=emp,KL=kl,pinsker_error_lower=max(0,(1-np.sqrt(kl/2))/2)))
pd.DataFrame(alias).to_csv(P/'alias_bounds.csv',index=False)
# Fit correctly specified quadratic basis, inspect coefficient allocation and independent-domain prediction
for seed in range(10):
 tr=np.random.default_rng(60000+seed);va=np.random.default_rng(61000+seed);e=tr.normal(size=(1024,2));u=tr.normal(size=(1024,1));noise=tr.normal(0,sigma,1024);ev=va.normal(size=(4096,2));uv=va.normal(size=(4096,1))
 for rho in [0,.5,.9,.99,.999]:
  xa=np.sqrt(1-rho)*e+np.sqrt(rho)*u;xv=np.sqrt(1-rho)*ev+np.sqrt(rho)*uv
  for n in [64,256,1024]:
   x=xa[:n];y=x[:,0]*x[:,1]+noise[:n];f=lambda x:np.column_stack([x[:,0]**2,x[:,0]*x[:,1],x[:,1]**2]);m=Ridge(alpha=1).fit(f(x),y);pred=m.predict(f(xv));pi=m.predict(f(ev));rows.append(dict(seed=seed,rho=rho,n=n,observed_rmse=np.sqrt(np.mean((pred-xv[:,0]*xv[:,1])**2)),independent_rmse=np.sqrt(np.mean((pi-ev[:,0]*ev[:,1])**2)),coef_a=m.coef_[0],coef_pair=m.coef_[1],coef_b=m.coef_[2],condition=np.linalg.cond(f(x)-f(x).mean(0))))
pd.DataFrame(rows).to_csv(P/'alias_fit.csv',index=False)
# Fixed width oracle projections; eigenbasis, quadratic target rank 2; best fixed linear width-1 projection has MSE >=2 (Gaussian independent)
rows=[]
for seed in range(10):
 tr=np.random.default_rng(62000+seed);va=np.random.default_rng(63000+seed);xa=tr.normal(size=(1024,4));xv=va.normal(size=(4096,4));noise=tr.normal(0,.25,1024)
 for n in [64,256,1024]:
  x=xa[:n]
  for task in ['linear','quadratic_rank2']:
   f=lambda x:x[:,0] if task=='linear' else x[:,0]**2+x[:,1]**2-2
   y=f(x)+noise[:n]
   for width in [1,2,4]:
    p=PolynomialFeatures(2,include_bias=False).fit(x[:,:width]);m=Ridge(alpha=1).fit(p.transform(x[:,:width]),y);v=m.predict(p.transform(xv[:,:width]));rows.append(dict(seed=seed,n=n,task=task,width=width,dev_mse=np.mean((v-f(xv))**2),population_floor=2 if task=='quadratic_rank2' and width==1 else 0))
pd.DataFrame(rows).to_csv(P/'width_metrics.csv',index=False)
# ILPD P1 exact dev membership; protected historical test IDs only for assertions
D=pd.read_csv(next((root/'09_datasets/raw').glob('*.csv')));D.Gender=D.Gender.map({'Male':0,'Female':1});D.Sickness=D.Sickness.replace(2,0);cols=list(D.columns[:-1]);spl=pd.read_csv(P.parent/'P1/splits.csv');hold=set(json.load(open(P.parent/'P1/audit.json'))['holdout']);rows=[];pred=[]
for seed in sorted(spl.seed.unique()):
 s=spl[(spl.seed==seed)&(spl.policy=='include_excluded')];tr=s[s.role=='train'].row.to_numpy();va=s[s.role=='val'].row.to_numpy();assert not(set(tr)&hold or set(va)&hold or set(tr)&set(va));a,b=D.loc[tr,cols],D.loc[va,cols];Y,V=D.loc[tr,'Sickness'],D.loc[va,'Sickness'];im=IterativeImputer(random_state=42).fit(a);sc=StandardScaler().fit(im.transform(a));a,b=sc.transform(im.transform(a)),sc.transform(im.transform(b));ts=[PCA(7,random_state=42).fit(a),FactorAnalysis(7,random_state=42).fit(a),LinearDiscriminantAnalysis(n_components=1).fit(a,Y)];A=[t.transform(a) for t in ts];B=[t.transform(b) for t in ts]
 for mode,x,z in [('raw',a,b),('pca7',A[0],B[0]),('fa7',A[1],B[1]),('lda1',A[2],B[2]),('combined15',np.column_stack(A),np.column_stack(B)),('raw_plus_combined',np.column_stack([a]+A),np.column_stack([b]+B))]:
  # secondary scaling ensures each feature on comparable scale; all training-only
  sc2=StandardScaler().fit(x);m=LogisticRegression(C=1,max_iter=1000).fit(sc2.transform(x),Y);p=m.predict_proba(sc2.transform(z))[:,1];rows.append(dict(seed=seed,model=mode,dim=x.shape[1],rank=np.linalg.matrix_rank(x-x.mean(0)),auc=roc_auc_score(V,p),ba=balanced_accuracy_score(V,p>=.5),brier=brier_score_loss(V,p),logloss=log_loss(V,p)));pred.extend(dict(seed=seed,model=mode,row=int(i),y=int(y),p=float(q)) for i,y,q in zip(va,V,p))
pd.DataFrame(rows).to_csv(P/'ilpd_metrics.csv',index=False);pd.DataFrame(pred).to_csv(P/'ilpd_predictions.csv',index=False)
print('alias fits 150, width fits 180, ILPD fits',len(rows),'predictions',len(pred));json.dump(dict(python=platform.python_version(),numpy=np.__version__,sklearn=sklearn.__version__,historical_holdout_predictions=0,alias_fit=150,width_fit=180,ilpd_fit=len(rows)),open(P/'other_meta.json','w'),indent=2)
