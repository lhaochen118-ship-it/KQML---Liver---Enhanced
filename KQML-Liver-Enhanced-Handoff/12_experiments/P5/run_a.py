import time, json, itertools
import numpy as np
import pandas as pd
from common import *
start=time.perf_counter(); rows=[]; diag=[]
rng=np.random.default_rng(54000); failures=0
for _ in range(100):
    M=rng.normal(size=(2,2)); V=M@M.T+.001*np.eye(2); c=rng.normal(size=2); rad=rng.uniform(.1,3); lo,hi=bounds(c,V,rad); ev,U=np.linalg.eigh(V); a=np.linspace(0,2*np.pi,8192); vv=np.linalg.norm(c[:,None]+rad*(U@np.diag(np.sqrt(ev)))@np.array([np.cos(a),np.sin(a)]),axis=0); true_lo=0 if c@np.linalg.solve(V,c)<=rad**2 else vv.min(); failures+=int(lo>true_lo+1e-10 or hi<vv.max()-1e-10)
try: fit(np.ones((20,2)),np.ones(20)); rank_guard=False
except ValueError:rank_guard=True
assert failures==0 and rank_guard
for dgp,n,rho in itertools.product(['gaussian','copula'],[64,256],[0,.9,.99]):
    df=n-P; rfull=np.sqrt(P*f.ppf(.95,P,df)); rjoint=np.sqrt(3*f.ppf(.95,3,df)); rblocks=[np.sqrt(len(g)*f.ppf(.975,len(g),df)) for g in GROUPS]; rt=t.ppf(1-.05/6,df)
    for rep in range(500):
        rng=np.random.default_rng(55000+rep); X=design(draw(rng,n,rho,dgp),dgp); y=X@THETA+SIG*rng.normal(size=n); b,V,s=fit(X,y)
        br=np.random.default_rng(95000+rep); ix=br.integers(0,n,size=(99,n)); xb=X[ix]; yb=y[ix]; bb=(np.linalg.pinv(xb)@yb[...,None])[...,0]; bad=int(np.sum(np.linalg.matrix_rank(xb)<P)); diag.append([dgp,n,rho,rep,np.linalg.cond(X),bad])
        for j,g in enumerate(GROUPS):
            c=b[g]; cov=V[np.ix_(g,g)]; truth=np.linalg.norm(THETA[g]); se=s*np.sqrt(np.diag(cov)); cl=c-rt*se; cu=c+rt*se; mn=np.maximum(0,np.maximum(cl,-cu)); mx=np.maximum(abs(cl),abs(cu))
            methods={'scheffe_triangle':bounds(c,cov,s*rfull,'triangle'),'rcsc_enclosure':bounds(c,cov,s*rfull),'profile_bonf':bounds(c,cov,s*rblocks[j]),'target_joint_F':bounds(c,cov,s*rjoint),'coordinate_bonf':(np.linalg.norm(mn),np.linalg.norm(mx)),'bootstrap_percentile':tuple(np.quantile(np.linalg.norm(bb[:,g],axis=1),[.0125,.9875]))}
            for method,(lo,hi) in methods.items():
                cv,err,res,ab=interval_stats(lo,hi,truth); rows.append([dgp,n,rho,rep,j,method,truth,lo,hi,hi-lo,cv,err,res,ab])
    print('A',dgp,n,rho,'elapsed',round(time.perf_counter()-start,1),flush=True)
    pd.DataFrame(rows,columns='dgp n rho rep group method truth lo hi width coverage wrong resolved abstain'.split()).to_csv('a_intervals.csv',index=False)
d=pd.DataFrame(rows,columns='dgp n rho rep group method truth lo hi width coverage wrong resolved abstain'.split()); keys=['dgp','n','rho','method']; joint=d.groupby(keys+['rep']).agg(coverage=('coverage','min'),wrong=('wrong','max'),resolved=('resolved','mean')).reset_index(); out=joint.groupby(keys).agg(coverage=('coverage','mean'),family_wrong=('wrong','mean'),resolved=('resolved','mean')).join(d.groupby(keys).width.median().rename('median_width')).reset_index(); out.to_csv('a_summary.csv',index=False); pd.DataFrame(diag,columns='dgp n rho rep condition bootstrap_rank_fail'.split()).to_csv('a_design.csv',index=False)
json.dump({'seconds':time.perf_counter()-start,'datasets':len(diag),'rows':len(d),'enclosure_failures':failures,'rank_guard':rank_guard,'bootstrap_replicates':99},open('a_meta.json','w'),indent=2)
