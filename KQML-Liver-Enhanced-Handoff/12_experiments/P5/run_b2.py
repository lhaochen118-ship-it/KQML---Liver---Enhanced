import time,itertools,json
import numpy as np,pandas as pd
from common import *
start=time.perf_counter(); rows=[]; selections=[]; policies=['random','D','target_A','c','minimax','target_D','block_log','minimax_exchange']; T=np.concatenate(GROUPS)
def maxeig(a):
    return (a[...,0,0]+a[...,1,1]+np.sqrt((a[...,0,0]-a[...,1,1])**2+4*a[...,0,1]**2))/2

def select(X,U,cost,cap,policy,seed):
    V=np.linalg.inv(X.T@X); available=np.ones(len(U),bool); inds=[]; spent=0; rng=np.random.default_rng(seed)
    while True:
        ii=np.flatnonzero(available&(cost<=cap-spent))
        if not len(ii):break
        if policy=='random':ix=rng.choice(ii)
        else:
            Z=U[ii]@V; denom=1+np.einsum('ij,ij->i',Z,U[ii]);
            if policy=='D':gain=np.log(denom)
            elif policy=='A':gain=(Z**2).sum(1)/denom
            elif policy=='target_A':gain=(Z[:,T]**2).sum(1)/denom
            elif policy=='c':gain=Z[:,9]**2/denom
            elif policy=='target_D':
                z=Z[:,T]; vv=V[np.ix_(T,T)]; gain=-np.log(np.maximum(1e-15,1-np.einsum('ij,jk,ik->i',z,np.linalg.inv(vv),z)/denom))
            elif policy=='block_log':
                z=Z[:,9:11]; a=V[9:11,9:11][None,:,:]-z[:,:,None]*z[:,None,:]/denom[:,None,None]; gain=np.log(maxeig(V[9:11,9:11])/maxeig(a))+np.log(V[11,11]/(V[11,11]-Z[:,11]**2/denom))
            else:
                before=max(maxeig(V[9:11,9:11]),V[11,11]); z=Z[:,9:11]; a=V[9:11,9:11][None,:,:]-z[:,:,None]*z[:,None,:]/denom[:,None,None]; after=np.maximum(maxeig(a),V[11,11]-Z[:,11]**2/denom);gain=before-after
            ix=ii[np.argmax(gain/cost[ii])]
        v=U[ix]; z=V@v; V-=np.outer(z,z)/(1+v@z);available[ix]=False;spent+=cost[ix];inds.append(int(ix))
    if policy=='minimax_exchange':
        # one deterministic pass; preserve individual label cost and fixed cardinality
        for k,old in enumerate(inds):
            v=U[old]; z=V@v; den=1-v@z
            if den<=1e-10:continue
            Vminus=V+np.outer(z,z)/den; available[old]=True; ii=np.flatnonzero(available&(cost==cost[old])); Z=U[ii]@Vminus; den=1+np.einsum('ij,ij->i',Z,U[ii]); z=Z[:,9:11]; a=Vminus[9:11,9:11][None,:,:]-z[:,:,None]*z[:,None,:]/den[:,None,None]; score=np.maximum(maxeig(a),Vminus[11,11]-Z[:,11]**2/den); ix=ii[np.argmin(score)]; v=U[ix]; z=Vminus@v;V=Vminus-np.outer(z,z)/(1+v@z);inds[k]=int(ix);available[ix]=False
    return inds,spent
# Verify update vs refactor
rng=np.random.default_rng(54000); X=rng.normal(size=(40,P));v=rng.normal(size=P);V=np.linalg.inv(X.T@X);z=V@v;assert np.max(abs(V-np.outer(z,z)/(1+v@z)-np.linalg.inv(X.T@X+np.outer(v,v))))<1e-10
for dgp,rho,mix,cap,seed,ratio in itertools.product(['gaussian','copula'],[.9,.99],[.01,.1],[8,32],range(54101,54106),[1,10]):
    if ratio==10 and cap!=32:continue
    rng=np.random.default_rng(seed);X=design(draw(rng,64,rho,dgp),dgp); U0=draw(rng,512,rho,dgp); U1=draw(rng,512,0,dgp); rare=rng.random(512)<mix; U0[rare]=U1[rare]; U=design(U0,dgp); cost=np.where(rare,ratio,1); y=X@THETA+SIG*rng.normal(size=64); yu=U@THETA+SIG*rng.normal(size=512)
    for policy in policies:
        t0=time.perf_counter(); inds,spent=select(X,U,cost,cap,policy,seed+888); XX=np.vstack([X,U[inds]]); yy=np.r_[y,yu[inds]]; b,V,s=fit(XX,yy); df=len(yy)-P; rad=s*np.sqrt(3*f.ppf(.95,3,df)); widths=[]; resolved=[]; wrong=[]; cov=[]
        for g in GROUPS:
            lo,hi=bounds(b[g],V[np.ix_(g,g)],rad); cv,e,r,a=interval_stats(lo,hi,np.linalg.norm(THETA[g]));widths.append(hi-lo);resolved.append(r);wrong.append(e);cov.append(cv)
        worst=max(maxeig(V[9:11,9:11]),V[11,11]); rows.append([dgp,rho,mix,cap,seed,ratio,policy,spent,len(inds),sum(rare[inds]),worst,max(widths),np.mean(resolved),max(wrong),min(cov),np.linalg.norm(b[9:]-THETA[9:]),np.linalg.norm(b-THETA),time.perf_counter()-t0]); selections.append({'dgp':dgp,'rho':rho,'mix':mix,'cap':cap,'seed':seed,'ratio':ratio,'policy':policy,'ids':inds})
cols='dgp rho mix budget seed cost_ratio policy spent labels rare_labels worst_variance worst_width resolved wrong coverage interaction_error reference_error seconds'.split();d=pd.DataFrame(rows,columns=cols);d.to_csv('b2_metrics.csv',index=False);json.dump(selections,open('b2_selections.json','w'));d.groupby(['cost_ratio','rho','mix','budget','policy'])[cols[7:]].mean().reset_index().to_csv('b2_summary.csv',index=False);json.dump({'seconds':time.perf_counter()-start,'runs':len(d)},open('b2_meta.json','w'));print('B done',len(d),time.perf_counter()-start)
