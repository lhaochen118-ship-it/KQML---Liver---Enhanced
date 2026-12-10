"""P4 engineering/theory checks only; no P5 training comparison or test access."""
import numpy as np, json, csv, pathlib
from scipy.linalg import eigh
from scipy.stats import f, chi2
from scipy.special import ndtr
P=pathlib.Path(__file__).parent
rng=np.random.default_rng(482604)
N=400000
z=rng.normal(size=(N,2)); rows=[]
for rho in [0.,.5,.9,.99,.999,-.9,-.99]:
    x=z[:,0]; y=rho*x+np.sqrt(1-rho*rho)*z[:,1]
    a=rho/(1+rho*rho); d=x*y-rho-a*(x*x+y*y-2)
    v=(1-rho*rho)**2/(1+rho*rho); mc=np.mean(d*d); kl=256*v/(2*.25**2)
    rows.append(dict(rho=rho,theory=v,mc=mc,relative_error=abs(mc/v-1),old_positive_alias=3*(1-rho)**2,kl=kl,pinsker=max(0,(1-np.sqrt(kl/2))/2)))
assert max(r['relative_error'] for r in rows)<.04
with open(P/'alias_optimized.csv','w') as fh:
    w=csv.DictWriter(fh,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
# Analytic certificate; coordinate invariance, witness feasibility and Sherman Morrison.
max_inv=max_witness=max_update=0.
for i in range(100):
    X=rng.normal(size=(60,6)); G=X.T@X; Gi=np.linalg.inv(G)
    A=rng.normal(size=(3,6)); B=A.T@A; C=rng.normal(size=(6,6))+4*np.eye(6)
    e=eigh(B,G,eigvals_only=True)[-1]; e2=eigh(C.T@B@C,C.T@G@C,eigvals_only=True)[-1]
    max_inv=max(max_inv,abs(e-e2)); c=rng.normal(size=6); d=Gi@c/np.sqrt(c@Gi@c)
    max_witness=max(max_witness,abs(d@G@d-1),abs(c@d-np.sqrt(c@Gi@c)))
    v=rng.normal(size=6); direct=Gi-np.linalg.inv(G+np.outer(v,v)); upd=np.outer(Gi@v,Gi@v)/(1+v@Gi@v)
    max_update=max(max_update,np.max(np.abs(direct-upd)))
assert max(max_inv,max_witness,max_update)<1e-8
# Conditional confidence set sanity using fixed Gaussian linear model, independent noise draws.
# Deliberately not candidate benchmarking; classical exact F coverage and conservative block intervals only.
covrows=[]; R=5000; n=64; p=6; sigma=.25; tau=.1
for rho in [0,.9,.99,.999]:
    xx=rng.normal(size=(n,2)); x=xx[:,0]; y=rho*x+np.sqrt(1-rho*rho)*xx[:,1]
    X=np.column_stack([np.ones(n),x,y,(x*x-1)/np.sqrt(2),(y*y-1)/np.sqrt(2),x*y]); G=X.T@X
    beta=np.array([0.,.5,0.,0.,0.,1.]); Y=(X@beta)[:,None]+sigma*rng.normal(size=(n,R)); bh=np.linalg.lstsq(X,Y,rcond=None)[0]; d=bh-beta[:,None]
    s2=np.sum((Y-X@bh)**2,axis=0)/(n-p); rad=np.sqrt(p*s2*f.ppf(.95,p,n-p)); statistic=np.sum(d*(G@d),axis=0)
    joint=statistic<=rad**2; Gi=np.linalg.inv(G); amp=np.abs(bh[5]); width=rad*np.sqrt(Gi[5,5]); lo=np.maximum(0,amp-width); hi=amp+width
    # group true pair amplitude = 1 on independent Gaussian Q, one exactly null main linear term.
    amp0=np.abs(bh[2]); width0=rad*np.sqrt(Gi[2,2]); l0=np.maximum(0,amp0-width0); u0=amp0+width0
    group=(lo<=1)&(hi>=1)&(l0<=0)&(u0>=0); false=((hi<tau)|(l0>tau)); resolved=(lo>tau).mean()
    covrows.append(dict(rho=rho,repetitions=R,joint_coverage=joint.mean(),two_group_coverage=group.mean(),any_wrong_declaration=false.mean(),pair_present_rate=resolved,median_pair_interval_width=float(np.median(hi-lo)),rank=int(np.linalg.matrix_rank(X))))
assert all(.935<r['joint_coverage']<.965 for r in covrows)
assert all(r['two_group_coverage']>=r['joint_coverage'] for r in covrows)
with open(P/'certificate_sanity.csv','w') as fh:
    w=csv.DictWriter(fh,fieldnames=covrows[0].keys());w.writeheader();w.writerows(covrows)
meta=dict(seed=482604,alias_draws_per_rho=N,algebra_trials=100,max_coordinate_invariance_error=max_inv,max_witness_error=max_witness,max_rank_one_update_error=max_update,conditional_noise_repetitions=R*len(covrows),scope='theory/engineering only; no candidate superiority, no historical test or independent test',numpy=np.__version__)
(P/'theory_check.json').write_text(json.dumps(meta,indent=2)); print(json.dumps(meta,indent=2)); print(rows); print(covrows)
