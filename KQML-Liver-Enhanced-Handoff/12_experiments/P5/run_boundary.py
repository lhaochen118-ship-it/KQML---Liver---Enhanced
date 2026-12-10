import numpy as np,pandas as pd,itertools,time,json
from scipy.stats import f,t
from common import *
start=time.perf_counter();rows=[]; T=np.concatenate(GROUPS)
for dgp,n,rho,rep in itertools.product(['gaussian','copula'],[64,256],[0,.9,.99],range(500)):
    rng=np.random.default_rng(58000+rep);X=design(draw(rng,n,rho,dgp),dgp);df=n-P;truth=THETA.copy();truth[9:11]*=.08;truth[11]=.12;y=X@truth+SIG*rng.normal(size=n);b,V,s=fit(X,y);vt=V[np.ix_(T,T)];rfull=np.sqrt(P*f.ppf(.95,P,df));rjoint=np.sqrt(3*f.ppf(.95,3,df));rs=np.array([np.sqrt(len(g)*f.ppf(.975,len(g),df)) for g in GROUPS]);scales=np.array([np.sqrt(len(g)*f.ppf(.95,len(g),df)) for g in GROUPS]);rt=t.ppf(1-.05/6,df);rc=np.random.default_rng(88000+rep);E=rc.normal(size=(999,3))@np.linalg.cholesky(vt).T / np.sqrt(rc.chisquare(df,999)[:,None]/df); scores=np.maximum(np.sqrt(np.einsum('bi,ij,bj->b',E[:,:2],np.linalg.inv(vt[:2,:2]),E[:,:2]))/scales[0],abs(E[:,2])/np.sqrt(vt[2,2])/scales[1]);r=np.partition(scores,949)[949]
    for j,g in enumerate(GROUPS):
        c=b[g];cov=V[np.ix_(g,g)];tr=np.linalg.norm(truth[g]);se=s*np.sqrt(np.diag(cov));cl=c-rt*se;cu=c+rt*se;mn=np.maximum(0,np.maximum(cl,-cu));mx=np.maximum(abs(cl),abs(cu));
        for m,(lo,hi) in {'profile_bonf':bounds(c,cov,s*rs[j]),'target_joint_F':bounds(c,cov,s*rjoint),'coordinate_bonf':(np.linalg.norm(mn),np.linalg.norm(mx)),'joint_MC_pivot':bounds(c,cov,s*r*scales[j]),'rcsc_enclosure':bounds(c,cov,s*rfull)}.items():
            cv,e,rsol,a=interval_stats(lo,hi,tr);rows.append([dgp,n,rho,rep,j,m,tr,lo,hi,cv,e,rsol,a])
d=pd.DataFrame(rows,columns='dgp n rho rep group method truth lo hi coverage wrong resolved abstain'.split());d.to_csv('boundary_metrics.csv',index=False);keys=['dgp','n','rho','method'];j=d.groupby(keys+['rep']).agg(coverage=('coverage','min'),wrong=('wrong','max'),resolved=('resolved','mean')).reset_index();j.groupby(keys)[['coverage','wrong','resolved']].mean().reset_index().to_csv('boundary_summary.csv',index=False);json.dump({'seconds':time.perf_counter()-start,'datasets':6000,'methods':30000},open('boundary_meta.json','w'));print(j.groupby('method')[['coverage','wrong','resolved']].mean())
