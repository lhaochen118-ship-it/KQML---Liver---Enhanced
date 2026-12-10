import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import numpy as np, pandas as pd, scipy, sklearn, time, hashlib, json, warnings
from pathlib import Path
from scipy.optimize import linear_sum_assignment, minimize
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.exceptions import ConvergenceWarning
P=Path(__file__).parent; rows=[]; checks=[]; splits=[]; preds={}; warns=[]
def hashidx(a): return hashlib.sha256(np.asarray(a,dtype=np.int64).tobytes()).hexdigest()
def logits(m,x):
    w,a,b=m; return np.maximum(x@w[:-1]+w[-1],0)@a+b
def pack(m): return (np.vstack([m.coefs_[0],m.intercepts_[0]]),m.coefs_[1],m.intercepts_[1])
def canon(m):
    w,a,b=m; n=np.maximum(np.linalg.norm(w,axis=0),1e-15); return w/n,a*n[:,None],b.copy()
def gauge(m,rng,L):
    w,a,b=m; perm=rng.permutation(w.shape[1]); s=np.exp(rng.uniform(-np.log(L),np.log(L),len(perm))); return w[:,perm]*s,a[perm]/s[:,None],b.copy()
def center(z):return z-z.mean(axis=1,keepdims=True)
def ridge(w,x,z):
    h=np.maximum(x@w[:-1]+w[-1],0); hm=h.mean(0); zm=z.mean(0); h=h-hm; a=np.linalg.solve(h.T@h+1e-3*np.eye(h.shape[1]),h.T@(z-zm)); return w,a,zm-hm@a

def align(a,b,cost,alpha=None):
    i,j=linear_sum_assignment(cost); assert np.array_equal(i,np.arange(len(i))); w,v,k=a; u,t,l=b
    al=.5 if alpha is None else alpha[i,j][None,:];return (w*al+u[:,j]*(1-al),(v+t[j])/2,(k+l)/2)
def costlocal(a,b,x):
    w,v,_=a; u,t,_=b; xx=np.c_[x,np.ones(len(x))]; h=xx@w; g=xx@u
    # Compare centered individual neuron logit contributions. Pair error is not global error.
    v=v-v.mean(1,keepdims=True);t=t-t.mean(1,keepdims=True); dotv=v@t.T; vv=(v*v).sum(1)[:,None]; tt=(t*t).sum(1)[None,:]
    best=np.full(dotv.shape,np.inf); alphas=np.zeros_like(best)
    for al in [0,.25,.5,.75,1]:
        r=np.maximum(al*h[:,:,None]+(1-al)*g[:,None,:],0); da=r-np.maximum(h,0)[:,:,None]; db=r-np.maximum(g,0)[:,None,:]
        err=((da*da).mean(0)*vv+(db*db).mean(0)*tt+2*(da*db).mean(0)*dotv)/4
        take=err<best; best=np.where(take,err,best); alphas=np.where(take,al,alphas)
    return best,alphas

def optimize(m,x,z):
    w,a,b=m; xx=np.c_[x,np.ones(len(x))]; p=w.size; q=a.size
    def objective(t):
        W=t[:p].reshape(w.shape); A=t[p:p+q].reshape(a.shape); B=t[p+q:]; h=xx@W; H=np.maximum(h,0); e=H@A+B-z; g=2*e/e.size
        return np.mean(e**2),np.r_[(xx.T@((g@A.T)*(h>0))).ravel(),(H.T@g).ravel(),g.sum(0)]
    t=np.r_[w.ravel(),a.ravel(),b]; res=minimize(objective,t,jac=True,method='L-BFGS-B',options={'maxiter':100,'ftol':1e-10}); t=res.x
    return (t[:p].reshape(w.shape),t[p:p+q].reshape(a.shape),t[p+q:]),res

def save():
    pd.DataFrame(rows).to_csv(P/'metrics.csv',index=False); pd.DataFrame(checks).to_csv(P/'gauge_checks.csv',index=False); pd.DataFrame(splits).to_csv(P/'splits.csv',index=False); np.savez_compressed(P/'predictions.npz',**preds); (P/'warnings.json').write_text(json.dumps(warns,indent=2))
for dataset in ['digits','synthetic']:
 for seed in range(310,315):
    rng=np.random.default_rng(seed)
    if dataset=='digits': X,y=load_digits(return_X_y=True)
    else:
        X=rng.normal(size=(2200,20)); teacher=np.maximum(X@rng.normal(size=(20,40))/np.sqrt(20)+rng.normal(size=40)*.3,0)@rng.normal(size=(40,4)); y=(teacher+rng.normal(size=teacher.shape)*.8).argmax(1)
    it,rest=train_test_split(np.arange(len(y)),test_size=.4,random_state=seed,stratify=y); ic,ie=train_test_split(rest,test_size=.625,random_state=seed+1,stratify=y[rest]);sc=StandardScaler().fit(X[it]); X=sc.transform(X); xt,xe=X[it],X[ie];
    rng.shuffle(ic); ic=ic[:256]; axis=np.argmax(np.var(X[it],axis=0)*sc.var_); order=np.argsort(X[ic,axis],kind="stable"); biased=ic[order[len(ic)//2:]]; random=ic[:len(biased)];
    splits.append(dict(dataset=dataset,seed=seed,train=hashidx(it),cal=hashidx(ic),dev=hashidx(ie),biased=hashidx(biased),random=hashidx(random),n_train=len(it),n_cal=len(ic),n_dev=len(ie),n_biased=len(biased),axis=int(axis))); preds[f'{dataset}_{seed}_indices']=ie; preds[f'{dataset}_{seed}_labels']=y[ie]
    ms=[]
    for j in range(2):
      with warnings.catch_warnings(record=True) as ww:
        warnings.simplefilter('always'); model=MLPClassifier(hidden_layer_sizes=(32,),activation='relu',solver='adam',max_iter=120,random_state=seed*2+j).fit(xt,y[it]); ms.append(pack(model)); warns.extend([dict(dataset=dataset,seed=seed,model=j,message=str(w.message)) for w in ww]);
    a=ms[0]; ca=canon(a)
    for scenario in ['independent']:
      orig=a if scenario=='copy' else ms[1]; target=center((logits(a,xe)+logits(orig,xe))/2); preds[f'{dataset}_{seed}_{scenario}_teacher']=target
      for envelope in [64]:
        b=gauge(orig,np.random.default_rng(seed+100),envelope); cb=canon(b); delta=np.max(np.abs(logits(b,xe)-logits(orig,xe))); assert delta<1e-8
        checks.append(dict(dataset=dataset,seed=seed,scenario=scenario,envelope=envelope,source_max_abs=delta))
        for mode,ix in [('full',ic)]+([('biased',biased),('random_small',random)] if scenario=='independent' and envelope==64 else []):
          xc=X[ix]; zc=center((logits(a,xc)+logits(b,xc))/2); t0=time.perf_counter();
          # canonical full parameter distance, normalized incoming plus outgoing magnitude
          aw,av,_=ca; bw,bv,_=cb; cost=((aw.T[:,None,:]-bw.T[None,:,:])**2).sum(2)+((av[:,None,:]-bv[None,:,:])**2).sum(2)
          wm=align(ca,cb,cost); h=np.maximum(xc@aw[:-1]+aw[-1],0); g=np.maximum(xc@bw[:-1]+bw[-1],0); sim=h.T@g/(np.linalg.norm(h,axis=0)[:,None]*np.linalg.norm(g,axis=0)[None,:]+1e-15); am=align(ca,cb,-sim)
          lc,al=costlocal(ca,cb,xc); lm=align(ca,cb,lc,al); rw=np.random.default_rng(seed+999).normal(size=aw.shape)/np.sqrt(aw.shape[0]);
          raw=tuple((x+y)/2 for x,y in zip(a,b)); methods={'raw':raw,'canonical':wm,'activation':am,'local':lm,'canonical_ridge':ridge(wm[0],xc,zc),'activation_ridge':ridge(am[0],xc,zc),'local_ridge':ridge(lm[0],xc,zc),'random_ridge':ridge(rw,xc,zc),'sourceA_ridge':ridge(ca[0],xc,zc),'sourceA':a,'sourceB':b}
          for init in ['canonical_ridge','activation_ridge','local_ridge','sourceA_ridge','random_ridge']:
            fitted,res=optimize(methods[init],xc,zc); methods[init+'_opt']=fitted; warns.append(dict(dataset=dataset,seed=seed,mode=mode,init=init,optimizer_success=bool(res.success),iterations=int(res.nit),message=str(res.message)))
          for name,model in methods.items():
            z=center(logits(model,xe)); key=f'{dataset}_{seed}_{scenario}_{envelope}_{mode}_{name}'; preds[key]=z; rows.append(dict(dataset=dataset,seed=seed,scenario=scenario,envelope=envelope,calibration=mode,n_cal=len(ix),method=name,rmse=np.sqrt(np.mean((z-target)**2)),accuracy=np.mean(z.argmax(1)==y[ie]),ensemble_accuracy=np.mean(target.argmax(1)==y[ie]),block_seconds=time.perf_counter()-t0))
    save(); print(dataset,seed,'done',len(rows),flush=True)
(P/'environment.json').write_text(json.dumps(dict(numpy=np.__version__,sklearn=sklearn.__version__,scipy=scipy.__version__,command='python run.py',seeds=list(range(310,315))),indent=2))
