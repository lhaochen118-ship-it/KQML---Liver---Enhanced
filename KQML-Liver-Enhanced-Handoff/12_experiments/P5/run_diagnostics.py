import time,json,itertools
import pandas as pd,numpy as np
from sklearn.metrics import roc_auc_score
from common import *
start=time.perf_counter();rows=[]
for dgp,n,rho,rep in itertools.product(['gaussian','copula'],[64,256],[0,.9,.99],range(500)):
    rng=np.random.default_rng(56000+rep);X=design(draw(rng,n,rho,dgp),dgp);y=X@THETA+SIG*rng.normal(size=n);b,V,s=fit(X,y);cond=np.linalg.cond(X)
    for j,g in enumerate(GROUPS):
        cov=V[np.ix_(g,g)];e=abs(np.linalg.norm(b[g])-np.linalg.norm(THETA[g]));rows.append([dgp,n,rho,rep,j,e,int(e>TAU),cond,np.sqrt(np.linalg.eigvalsh(cov)[-1]),np.sqrt(np.trace(cov)),np.sqrt(np.max(np.diag(cov)))])
d=pd.DataFrame(rows,columns='dgp n rho rep group amplitude_error failure condition contrast_amp trace_amp max_marginal_amp'.split());d.to_csv('h011_diagnostic.csv',index=False);out=[]
for (dgp,n),g in d.groupby(['dgp','n']):
    for col in ['condition','contrast_amp','trace_amp','max_marginal_amp']:out.append([dgp,n,col,roc_auc_score(g.failure,g[col])])
pd.DataFrame(out,columns=['dgp','n','diagnostic','auc']).to_csv('h011_summary.csv',index=False)
# B3 fixed pool, noise replications after covariate-only selection, audit no labels used
sel=json.load(open('b2_selections.json')); rows=[]
for rec in sel:
    if (rec['dgp'],rec['rho'],rec['mix'],rec['cap'],rec['seed'])!=('gaussian',.99,.01,32,54101):continue
    rng=np.random.default_rng(rec['seed']);X=design(draw(rng,64,.99,'gaussian'),'gaussian');U0=draw(rng,512,.99,'gaussian');U1=draw(rng,512,0,'gaussian');rare=rng.random(512)<.01;U0[rare]=U1[rare];U=design(U0,'gaussian');idx=rec['ids']; XX=np.vstack([X,U[idx]]);df=len(XX)-P;rad=np.sqrt(3*f.ppf(.95,3,df));q,r=np.linalg.qr(XX,mode='reduced');ri=np.linalg.inv(r);V=ri@ri.T
    for rep in range(500):
        rng=np.random.default_rng(97500+rep); noise=np.r_[rng.normal(size=64),rng.normal(size=512)[idx]]*SIG; yy=XX@THETA+noise;b=ri@(q.T@yy);s=np.linalg.norm(yy-XX@b)/np.sqrt(df);cv=[];err=[];res=[];width=[]
        for g in GROUPS:
            lo,hi=bounds(b[g],V[np.ix_(g,g)],rad*s);a,e,c,_=interval_stats(lo,hi,np.linalg.norm(THETA[g]));cv.append(a);err.append(e);res.append(c);width.append(hi-lo)
        rows.append([rec['ratio'],rec['policy'],rep,min(cv),max(err),np.mean(res),max(width),np.linalg.norm(b[9:]-THETA[9:])])
d=pd.DataFrame(rows,columns='cost_ratio policy rep coverage wrong resolved worst_width interaction_error'.split());d.to_csv('b3_conditional.csv',index=False);d.groupby(['cost_ratio','policy'])[['coverage','wrong','resolved','worst_width','interaction_error']].mean().reset_index().to_csv('b3_summary.csv',index=False)
# load C2 definitions without experiment loop
ns={};exec(open('run_c2.py').read().split('for task,n,rho,seed in itertools.product')[0],ns); rows=[]
for n,rho,seed in itertools.product([64,256],[0,.9],range(54201,54206)):
    rng=np.random.default_rng(seed);vrng=np.random.default_rng(seed+100000);tr=draw(rng,n,rho,'copula')[:,:2];val=draw(vrng,1024,rho,'copula')[:,:2];task='weak_pair';q=ns['Q'];qw=ns['qw'];truth=ns['truth'];tq=truth(q,task);mu=qw.ravel()@tq;sd=np.sqrt(qw.ravel()@((tq-mu)**2));tq=(tq-mu)/sd;tv=(truth(val,task)-mu)/sd; y=(truth(tr,task)-mu)/sd+.25*rng.normal(size=n);X=ns['design2'](tr); V=ns['design2'](val);QD=ns['QD'];tc=QD.T@(qw.ravel()*tq)
    for method in ['iwmb','dir_iwmb']:
        co,b,info,_=ns['fitgrid'](X,y,method,[(.01,g) for g in [0,.25,1,4]])
        for j,gamma in enumerate([0,.25,1,4]):rows.append([n,rho,seed,method,gamma,np.sqrt(np.mean((V@co[j]+b[j]-tv)**2)),np.linalg.norm(co[j,10:]-tc[10:]),np.linalg.norm(co[j,10:]),info[-1]])
d=pd.DataFrame(rows,columns='n rho seed method gamma obs_rmse interaction_rmse amplitude info_pair'.split());d.to_csv('c3_fixed_penalty.csv',index=False);d.groupby(['rho','method','gamma'])[['obs_rmse','interaction_rmse','amplitude']].mean().reset_index().to_csv('c3_summary.csv',index=False)
json.dump({'seconds':time.perf_counter()-start,'H011_group_rows':12000,'B3_noise_draw_evaluations':8000,'C3_fits':len(d)},open('diagnostics_meta.json','w'));print('done',time.perf_counter()-start)
