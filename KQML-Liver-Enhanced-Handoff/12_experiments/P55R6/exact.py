import numpy as np, pandas as pd
from scipy.special import expit, logit
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from pathlib import Path
out=Path(__file__).parent
rows=[]; audits=[]
def em(p,pi):
    r=pi
    for _ in range(1000):
        q=expit(logit(p)+logit(r)-logit(pi)); rn=np.clip(q.mean(),1e-6,1-1e-6)
        if abs(r-rn)<1e-9: break
        r=rn
    return r
X,Y=load_digits(return_X_y=True); mask=np.isin(Y,[3,8]); X=X[mask]/16; Y=(Y[mask]==8).astype(int)
for family in ['gaussian','digits_teacher']:
 for seed in range(8):
    rng=np.random.default_rng(1800+seed)
    if family=='gaussian':
      y=rng.integers(0,2,60000); x=rng.normal((2*y-1)*.8,1); p=expit(1.6*x)
    else:
      a,b,c,d=train_test_split(X,Y,test_size=.45,stratify=Y,random_state=seed)
      model=LogisticRegression(C=.25,max_iter=1000).fit(a,c); p=model.predict_proba(b)[:,1]
    p=np.clip(p,1e-6,1-1e-6); pi=p.mean()
    for prior in [pi,.65,.8,.9]:
      w=prior*p/pi+(1-prior)*(1-p)/(1-pi); inds=rng.choice(len(p),8192,p=w/w.sum()); s=p[inds]; q=expit(logit(s)+logit(prior)-logit(pi)); phat=em(s,pi); e=expit(logit(s)+logit(phat)-logit(pi)); mid=(s+q)/2
      a=s>=.5; b=q>=.5; dis=np.flatnonzero(a!=b); mass=len(dis)/len(s)
      for world,t in [('C',s),('L',q)]:
        delta=(b.astype(float)-a.astype(float))*(1-2*t); truth=delta.mean()
        rows.append(dict(family=family,seed=seed,prior=prior,null=prior==pi,world=world,pi=pi,em_prior=phat,source_regret=np.mean((s-t)**2),oracle_regret=np.mean((q-t)**2),em_regret=np.mean((e-t)**2),mid_regret=np.mean((mid-t)**2),dis_mass=mass,risk_diff=truth))
        if prior==pi or not len(dis): continue
        for n in [8,32,128]:
          for design in ['uniform','disagreement']:
            ix=rng.choice(len(s) if design=='uniform' else dis,size=(400,n),replace=True); yy=rng.random(ix.shape)<t[ix]; diff=(b[ix].astype(float)-a[ix].astype(float))*(1-2*yy.astype(float)); est=diff.mean(1)*(mass if design=='disagreement' else 1)
            llr=np.where(yy,np.log(q[ix]/s[ix]),np.log((1-q[ix])/(1-s[ix]))).sum(1); oracle_sign=np.where(llr>0,-1,np.where(llr<0,1,0)); sign=np.sign(est); true_sign=np.sign(truth)
            acc=lambda z:np.mean((z==true_sign)+.5*(z==0)*(true_sign!=0))
            audits.append(dict(family=family,seed=seed,prior=prior,world=world,budget=n,design=design,truth=truth,mean_est=est.mean(),rmse=np.sqrt(np.mean((est-truth)**2)),sign_acc=acc(sign),oracle_acc=acc(oracle_sign),dis_mass=mass))
pd.DataFrame(rows).to_csv(out/'exact.csv',index=False); pd.DataFrame(audits).to_csv(out/'audit.csv',index=False)
r=pd.DataFrame(rows); a=pd.DataFrame(audits); print('rows',len(r),len(a)); print(r[~r.null].groupby(['family','world'])[['source_regret','oracle_regret','em_regret','mid_regret','risk_diff','dis_mass']].mean()); print(a.groupby(['family','budget','design'])[['rmse','sign_acc','oracle_acc']].mean()); print('max midpoint identity error',abs(r.mid_regret-(r.source_regret+r.oracle_regret)/4).max()); print('null max oracle regret',r[r.null].oracle_regret.max()); print('EM success L/C',r[~r.null].assign(ok=lambda x:np.where(x.world=='L',x.em_regret<x.source_regret,x.em_regret>x.source_regret)).groupby(['family','world']).ok.mean())
