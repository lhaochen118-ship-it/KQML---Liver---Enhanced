import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import numpy as np,pandas as pd,json
from scipy.special import expit,logit
from scipy.optimize import brentq
from sklearn.linear_model import LogisticRegression
O=Path(__file__).resolve().parent;rng=np.random.default_rng(53002)
x=np.array([[0,0],[0,1],[1,0],[1,1]],float);F=np.c_[x,x.prod(1)];c=np.array([1,-1,-1,1]);rows=[];population=[];fitcount=0;skip=0
for task,inter in [('additive',0.),('genuine_logit_pair',1.)]:
 z=1.5*x[:,0]+1.2*x[:,1]+inter*x.prod(1)
 for pi in [.1,.3,.5]:
  b=brentq(lambda b:expit(z+b).mean()-pi,-20,20);l=z+b;p=expit(l)
  for target in [.01,.05,.1,.3,.5,.7,.9,.95,.99]:
   delta=logit(target)-logit(pi);q=expit(l+delta);targetmass=.25*(target*p/pi+(1-target)*(1-p)/(1-pi)); assert np.allclose(targetmass.sum(),1) and abs(targetmass@q-target)<1e-10
   a=z-inter*x.prod(1)+b+delta; base=expit(a)
   # exact projection decomposition on fixed uniform reference
   population.append(dict(task=task,source=pi,target=target,delta=delta,logit_pair=c@(l+delta),risk_pair=c@q,additive_link_risk_pair=c@base,interaction_increment=c@(q-base),target_mean=targetmass@q,reference_mean=q.mean()))
  for n in [128,512]:
   for rep in range(30):
    ids=rng.integers(0,4,n);y=rng.binomial(1,p[ids]);
    if len(np.unique(y))<2:skip+=1;continue
    for family,features in [('full',F),('additive',x)]:
     for weighted in [False,True]:
      model=LogisticRegression(C=1.,class_weight='balanced' if weighted else None,max_iter=1000,tol=1e-10).fit(features[ids],y);fitcount+=1
      raw=model.decision_function(features);offset=np.log((n-y.sum())/y.sum()) if weighted else 0.
      for corrected in ([False,True] if weighted else [False]):
       ls=raw-offset if corrected else raw
       for target in [.05,.5,.9]:
        delta=logit(target)-logit(pi);qt=expit(l+delta);ph=expit(ls+delta);mass=.25*(target*p/pi+(1-target)*(1-p)/(1-pi))
        rows.append(dict(task=task,source=pi,n=n,rep=rep,family=family,method='weighted_corrected' if corrected else ('weighted_raw' if weighted else 'unweighted'),target=target,posterior_rmse=np.sqrt(np.mean((ph-qt)**2)),target_excess_brier=np.sum(mass*(ph-qt)**2),risk_pair_error=abs(c@(ph-qt)),logit_pair_error=abs(c@(ls-l)),risk_pair=c@ph,true_risk_pair=c@qt,sign_correct=np.sign(c@ph)==np.sign(c@qt),sample_prevalence=y.mean()))
pd.DataFrame(population).to_csv(O/'transport_population.csv',index=False);df=pd.DataFrame(rows);df.to_csv(O/'transport_metrics.csv',index=False);df.groupby(['task','source','n','family','method','target'])[['posterior_rmse','target_excess_brier','risk_pair_error','logit_pair_error','sign_correct']].mean().to_csv(O/'transport_summary.csv');json.dump({'datasets':360,'fits':fitcount,'skip_single_class':skip,'rows':len(rows),'seed':53002},open(O/'transport_meta.json','w'),indent=2)
print('fits',fitcount,'rows',len(rows),'skip',skip)
