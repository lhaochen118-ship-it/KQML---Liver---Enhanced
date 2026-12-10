import time,itertools,json,warnings
import numpy as np,pandas as pd
from scipy.special import ndtr
from sklearn.linear_model import ARDRegression
from sklearn.model_selection import KFold
from common import draw
start=time.perf_counter(); rows=[]; params=[]; pred=[]; cvrows=[]; groups=[np.arange(5),np.arange(5,10),np.arange(10,35)]; p=35
# Reference fixed quadrature (Gauss-Legendre; hinge at zero, split intervals)
z,w=np.polynomial.legendre.leggauss(64); z=np.r_[(z-1)/2,(z+1)/2]; w=np.r_[w,w]/4

def raw(x):return np.stack([x,x*x,np.sin(2*np.pi*x),np.cos(2*np.pi*x),np.maximum(0,x)],axis=-1)
R=raw(z); mu=w@R; R-=mu; E,U=np.linalg.eigh(R.T@(w[:,None]*R)); W=U@np.diag(1/np.sqrt(E))@U.T
assert np.max(np.abs((R@W).T@(w[:,None]*(R@W))-np.eye(5)))<1e-9

def design2(x):
    a=(raw(x[:,0])-mu)@W;b=(raw(x[:,1])-mu)@W;return np.column_stack([a,b,(a[:,:,None]*b[:,None,:]).reshape(-1,25)])
Q=np.stack(np.meshgrid(z,z,indexing='ij'),axis=-1).reshape(-1,2); qw=np.outer(w,w); QD=design2(Q)
assert np.max(abs(QD.T@(qw.ravel()[:,None]*QD)-np.eye(p)))<1e-8

def truth(x,task):
    a,b=x.T
    if task=='periodic':return np.sin(2*np.pi*a)+.6*np.cos(2*np.pi*b)
    if task=='local':return np.exp(-((a-.25)/.18)**2)+.6*np.maximum(0,b+.15)
    if task=='mixed':return .6*np.sin(2*np.pi*a)+.8*np.maximum(0,b)+.7*np.sin(2*np.pi*a)*np.maximum(0,b)
    return a*b

def gstats(X,y):
    xm=X.mean(0);ym=y.mean(); Z=X-xm; v=y-ym; G=Z.T@Z/len(y); h=Z.T@v/len(y); block=[]; eigs=[]
    for g in groups:
        o=np.setdiff1d(np.arange(p),g); residual=G[np.ix_(g,g)]-G[np.ix_(g,o)]@np.linalg.pinv(G[np.ix_(o,o)],rcond=1e-9)@G[np.ix_(o,g)]; ev,eu=np.linalg.eigh((residual+residual.T)/2);block.append(max(1e-6,ev[0]));eigs.append((np.maximum(ev,1e-6),eu))
    return xm,ym,Z,v,G,h,np.array(block),eigs

def configs(method):
    if method=='ridge':return [(float(l),0) for l in np.geomspace(.001,10,20)]
    if method=='group':return [(float(l),0) for l in np.geomspace(.001,1,20)]
    if method in ['iwmb','dir_iwmb']:return list(itertools.product([.001,.01,.1,1,10],[0,.25,1,4]))
    return list(itertools.product([10,100,1000,10000,100000],[1e-6,1e-4,.01,.1]))

def fitgrid(X,y,method,cs):
    xm,ym,Z,v,G,h,info,eigs=gstats(X,y); out=[]; converged=[]
    if method=='group':
        # vectorized FISTA, objective .5 MSE + lambda sum sqrt(group size)*norm
        lam=np.array([c[0] for c in cs])[:,None]; L=np.linalg.eigvalsh(G)[-1]; B=np.zeros((len(cs),p)); A=B.copy(); t=1.
        for i in range(350):
            new=A-(A@G-h)/L
            for g in groups:
                a=new[:,g]; norm=np.linalg.norm(a,axis=1,keepdims=True); new[:,g]=a*np.maximum(0,1-lam*np.sqrt(len(g))/(L*np.maximum(norm,1e-30)))
            tt=(1+np.sqrt(1+4*t*t))/2;A=new+(t-1)/tt*(new-B); B=new;t=tt
        # normalized proximal-gradient mapping residual (KKT diagnostic)
        prox=B-(B@G-h)/L
        for g in groups:
            a=prox[:,g]; norm=np.linalg.norm(a,axis=1,keepdims=True);prox[:,g]=a*np.maximum(0,1-lam*np.sqrt(len(g))/(L*np.maximum(norm,1e-30)))
        converged=(L*np.linalg.norm(prox-B,axis=1)<1e-3).tolist();out=B
    else:
        for l,gamma in cs:
            if method=='ard':
                m=ARDRegression(max_iter=150,tol=1e-3,fit_intercept=False,threshold_lambda=l,lambda_1=gamma,lambda_2=gamma);m.fit(Z,v);b=m.coef_;converged.append(None)
            else:
                weights=np.ones(p)
                if method=='iwmb':
                    for g,k in zip(groups,info):weights[g]=min(100,1+gamma/np.sqrt(k+1e-6))
                pen=np.diag(l*weights)
                if method=='dir_iwmb':
                    for g,(ev,eu) in zip(groups,eigs):pen[np.ix_(g,g)]=l*(eu*np.minimum(100,1+gamma/np.sqrt(ev+1e-6)))@eu.T
                b=np.linalg.solve(G+pen,h);converged.append(True)
            out.append(b)
    B=np.asarray(out); return B,ym-B@xm,info,converged

for task,n,rho,seed in itertools.product(['periodic','local','mixed','weak_pair'],[64,256],[0,.9],range(54201,54206)):
    rng=np.random.default_rng(seed); vrng=np.random.default_rng(seed+100000); tr=draw(rng,n,rho,'copula')[:,:2]; val=draw(vrng,1024,rho,'copula')[:,:2]; tQ=truth(Q,task); mean=qw.ravel()@tQ; sd=np.sqrt(qw.ravel()@((tQ-mean)**2)); tq=(tQ-mean)/sd; tv=(truth(val,task)-mean)/sd; y=(truth(tr,task)-mean)/sd+.25*rng.normal(size=n);X=design2(tr); V=design2(val); tmat=tq.reshape(len(z),len(z)); ti=tmat-(tmat@w)[:,None]-(w@tmat)[None,:]+w@tmat@w
    folds=list(KFold(n_splits=3,shuffle=True,random_state=seed).split(X));
    for method in ['ridge','ard','group','iwmb','dir_iwmb']:
        t0=time.perf_counter();cs=configs(method); scores=np.zeros(len(cs)); cvc=0
        for a,b in folds:
            co,inter,_,conv=fitgrid(X[a],y[a],method,cs); scores+=np.mean((X[b]@co.T+inter-y[b,None])**2,axis=0)/3; cvc+=sum(x is False for x in conv)
        best=np.argmin(scores); coef,inter,info,conv=fitgrid(X,y,method,[cs[best]]); b=coef[0]; bias=inter[0]; vp=V@b+bias; qp=QD@b+bias; pm=qp.reshape(len(z),len(z)); pi=pm-(pm@w)[:,None]-(w@pm)[None,:]+w@pm@w
        err=np.sqrt(np.sum(qw*(pi-ti)**2)); amp=np.sqrt(np.sum(qw*pi*pi)); trueamp=np.sqrt(np.sum(qw*ti*ti)); rmse=np.sqrt(np.mean((vp-tv)**2)); qerr=np.sqrt(qw.ravel()@((qp-tq)**2)); rows.append([task,n,rho,seed,method,*cs[best],scores[best],rmse,qerr,err,amp,trueamp,*info,conv[0],cvc,time.perf_counter()-t0]);params.append(np.r_[bias,b]);pred.append(vp);cvrows.append(scores)
    if seed==54005:print('C',task,n,rho,round(time.perf_counter()-start,1),flush=True)
    pd.DataFrame(rows,columns='task n rho seed method lambda gamma cv_mse obs_rmse reference_rmse interaction_rmse amplitude true_amplitude info1 info2 info_pair converged cv_nonconverged seconds'.split()).to_csv('c2_metrics.csv',index=False)
np.savez_compressed('c2_arrays.npz',coef=np.array(params),observed_predictions=np.array(pred),cv_scores=np.array(cvrows));d=pd.read_csv('c2_metrics.csv');d.groupby(['task','n','rho','method'])[['obs_rmse','reference_rmse','interaction_rmse','amplitude','seconds']].mean().reset_index().to_csv('c2_summary.csv',index=False);json.dump({'seconds':time.perf_counter()-start,'outer_fits':len(d),'inner_fits':len(d)*60,'p':36,'ref_points':len(Q)},open('c2_meta.json','w'));print('C done',len(d),time.perf_counter()-start)
