import numpy as np,pandas as pd
from scipy.optimize import minimize
rows=[];allocs=[];w=np.array([.30,.23,.16,.12,.08,.06,.035,.015]);w/=w.sum();H=len(w);T=4
base=np.full((H,T),.25);het=np.full((H,T),.03);het[[0,2,4,6],np.arange(T)]=[.95,.85,.95,.95];rare=np.full((H,T),.02);rare[[4,5,6,7],np.arange(T)]=.98;worlds={'homogeneous':base,'heterogeneous':het,'rare':rare,'pilot_mismatch':het}
def allocation(v,n,kind):
 success=True
 if kind=='proportional':p=w
 elif kind=='equal':p=np.ones(H)/H
 elif kind=='neyman':p=w*np.sqrt(v.mean(1))
 else:
  a=w[:,None]**2*v
  def con(z):return z[-1]-(a/z[:-1,None]).sum(0)
  z0=np.r_[np.full(H,1/H),np.max((a*H).sum(0))*1.1];res=minimize(lambda z:z[-1],z0,method='SLSQP',bounds=[(1/n,1)]*H+[(0,None)],constraints=[{'type':'eq','fun':lambda z:z[:-1].sum()-1},{'type':'ineq','fun':con}],options={'ftol':1e-9,'maxiter':100});success=res.success;p=res.x[:-1] if success else w
 p=p/p.sum();raw=p*(n-H);out=np.floor(raw).astype(int)+1;out[np.argsort(-(raw-np.floor(raw)))[:n-out.sum()]]+=1;return out,success
for world,p in worlds.items():
 mu=.15*p*np.array([1,-1,1,-1]);var=p-mu**2;truth=w@mu
 for budget in [160,400]:
  oracle,ok=allocation(var,budget-60,'minimax')
  for rep in range(200):
   r=np.random.default_rng(56000+rep+budget*100+list(worlds).index(world)*100000);n0=np.array([8,8,8,8,7,7,7,7]);pilotp=np.roll(p,2,axis=0) if world=='pilot_mismatch' else p;pilotmu=.15*pilotp*np.array([1,-1,1,-1]);vv=[]
   for h,n in enumerate(n0):
    u=r.random((n,T));d=np.where(u<(pilotp[h]+pilotmu[h])/2,1,np.where(u<pilotp[h],-1,0));vv.append(d.var(0,ddof=1))
   v=.9*np.array(vv)+.1*.25;streams=[r.random((budget,T)) for h in range(H)]
   for kind in ['proportional','equal','neyman','minimax','oracle']:
    n,success=(oracle,ok) if kind=='oracle' else allocation(v,budget-60,kind);est=np.zeros(T);se=np.zeros(T)
    for h,m in enumerate(n):
     u=streams[h][:m];d=np.where(u<(p[h]+mu[h])/2,1,np.where(u<p[h],-1,0));est+=w[h]*d.mean(0);se+=w[h]**2*(d.var(0,ddof=1) if m>1 else 1)/m
    allocs.append(dict(world=world,budget=budget,rep=rep,method=kind,success=success,**{f'n{i}':z for i,z in enumerate(n)}))
    for j in range(T):rows.append(dict(world=world,budget=budget,rep=rep,method=kind,target=j,est=est[j],truth=truth[j],err=est[j]-truth[j],se=se[j]**.5,cover=abs(est[j]-truth[j])<=1.96*se[j]**.5,exact_var=np.sum(w*w*var[:,j]/n)))
  print(world,budget,flush=True)
pd.DataFrame(rows).to_csv('b_metrics.csv',index=False);pd.DataFrame(allocs).to_csv('b_allocations.csv',index=False)
