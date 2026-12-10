import time,itertools,json
import numpy as np,pandas as pd
from scipy.stats import f,t
from common import *
start=time.perf_counter(); rows=[]; done=set(); import os
if os.path.exists('a2_intervals.csv'):
    old=pd.read_csv('a2_intervals.csv'); rows=old.values.tolist(); done=set(map(tuple,old[['dgp','n','rho','stress']].drop_duplicates().values))
T=np.concatenate(GROUPS)
for dgp,n,rho,stress in itertools.product(['gaussian','copula'],[64,256],[0,.9,.99],['exact','hetero','omitted']):
    if stress!='exact' and (dgp!='gaussian' or n!=256 or rho==0):continue
    if (dgp,n,rho,stress) in done:continue
    df=n-P; block_r=np.array([np.sqrt(len(g)*f.ppf(.975,len(g),df)) for g in GROUPS]); joint_r=np.sqrt(3*f.ppf(.95,3,df)); rt=t.ppf(1-.05/6,df); scales=np.array([np.sqrt(len(g)*f.ppf(.95,len(g),df)) for g in GROUPS]);
    for rep in range(500):
        rng=np.random.default_rng(56000+rep); xx=draw(rng,n,rho,dgp); X=design(xx,dgp); noise=SIG*rng.normal(size=n); true1=1.
        if stress=='hetero':noise=noise*(.35+abs(xx[:,0]))
        y=X@THETA+noise
        if stress=='omitted':y+=.35*(xx[:,0]**3-3*xx[:,0])/np.sqrt(6)*xx[:,1];true1=np.sqrt(1+.35**2)
        b,V,s=fit(X,y); vt=V[np.ix_(T,T)]; rngc=np.random.default_rng(86000+rep); E=rngc.normal(size=(999,3))@np.linalg.cholesky(vt).T / np.sqrt(rngc.chisquare(df,size=999)[:,None]/df)
        # group Mahalanobis pivot, common unknown variance -> multivariate t
        def maxscore(E):
            return np.maximum(np.sqrt(np.einsum('bi,ij,bj->b',E[:,:2],np.linalg.inv(vt[:2,:2]),E[:,:2]))/scales[0],abs(E[:,2])/np.sqrt(vt[2,2])/scales[1])
        rad=np.partition(maxscore(E),949)[949]
        br=np.random.default_rng(96000+rep);ix=br.integers(0,n,(99,n));bb=(np.linalg.pinv(X[ix])@y[ix][...,None])[...,0];bscore=maxscore((bb[:,T]-b[T])/s);boot=np.partition(bscore,94)[94]
        for j,g in enumerate(GROUPS):
            c=b[g];cov=V[np.ix_(g,g)];true=true1 if j==0 else 0.; se=s*np.sqrt(np.diag(cov));cl=c-rt*se;cu=c+rt*se;mn=np.maximum(0,np.maximum(cl,-cu));mx=np.maximum(abs(cl),abs(cu));
            methods={'profile_bonf':bounds(c,cov,s*block_r[j]),'target_joint_F':bounds(c,cov,s*joint_r),'coordinate_bonf':(np.linalg.norm(mn),np.linalg.norm(mx)),'joint_MC_pivot':bounds(c,cov,s*rad*scales[j]),'centered_bootstrap':bounds(c,cov,s*boot*scales[j])}
            for m,(lo,hi) in methods.items():
                cv,err,res,ab=interval_stats(lo,hi,true);rows.append([dgp,n,rho,stress,rep,j,m,true,lo,hi,hi-lo,cv,err,res,ab])
    print('A2',dgp,n,rho,stress,round(time.perf_counter()-start,1),flush=True)
    pd.DataFrame(rows,columns='dgp n rho stress rep group method truth lo hi width coverage wrong resolved abstain'.split()).to_csv('a2_intervals.csv',index=False)
d=pd.DataFrame(rows,columns='dgp n rho stress rep group method truth lo hi width coverage wrong resolved abstain'.split());keys=['dgp','n','rho','stress','method'];j=d.groupby(keys+['rep']).agg(coverage=('coverage','min'),wrong=('wrong','max'),resolved=('resolved','mean')).reset_index();j.groupby(keys).agg(coverage=('coverage','mean'),family_wrong=('wrong','mean'),resolved=('resolved','mean')).join(d.groupby(keys).width.median().rename('median_width')).reset_index().to_csv('a2_summary.csv',index=False);json.dump({'datasets':len(d)//10,'method_evaluations':len(d)//2,'seconds':time.perf_counter()-start},open('a2_meta.json','w'))
