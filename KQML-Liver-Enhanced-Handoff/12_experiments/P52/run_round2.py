# Post-hoc development: exact support function LP + cutting-plane affine CI.
import numpy as np,pandas as pd,time,json
from scipy.optimize import linprog,minimize,LinearConstraint,brentq
from scipy.stats import norm
from scipy.spatial.distance import cdist
from pathlib import Path
P=Path(__file__).parent;t0=time.time();sig=.2;z=norm.ppf(.975);tau=.1
u=np.linspace(-1,1,7); X=np.array([(a,b) for a in u for b in u]);m=len(X);c=X[:,0]*X[:,1];c=c/np.sqrt(np.mean(c*c))/m;D=cdist(X,X,'cityblock');ed=np.argwhere(np.isclose(D,1/3));E=np.zeros((len(ed),m));E[np.arange(len(ed)),ed[:,0]]=1;E[np.arange(len(ed)),ed[:,1]]=-1
v=(X[:,0]-X[:,1])**2-.7**2;g=np.zeros(m);g[v>0]=np.exp(-.25/v[v>0]);fs={'null':.2*X[:,0],'pair':.65*X[:,0]*X[:,1],'hidden':-.9*g*X[:,0]*X[:,1]}

def solve(w,o,L):
 d=c.copy();d[o]-=w;res=linprog(-d,A_ub=E,b_ub=np.full(len(E),L/3),bounds=[(-1,1)]*m,method='highs');assert res.success;return -res.fun,res.x

def cut(N,L):
 o=N>0;k=o.sum();s=sig/np.sqrt(N[o]);w=np.zeros(k);b,f=solve(w,o,L);cuts=[f,-f];best=(b,w.copy(),b,0);success=0;gap=np.nan
 for it in range(40):
  F=np.array(cuts);A=np.column_stack([F[:,o],np.ones(len(F))]);constraint=LinearConstraint(A,F@c,np.inf)
  def fun(a):return a[-1]+z*np.sqrt(np.sum((a[:-1]*s)**2)+1e-20)
  def jac(a):return np.r_[z*a[:-1]*s*s/np.sqrt(np.sum((a[:-1]*s)**2)+1e-20),1.]
  res=minimize(fun,np.r_[w,b],jac=jac,constraints=[constraint],bounds=[(None,None)]*k+[(0,None)],method='SLSQP',options={'ftol':1e-10,'maxiter':200});w=res.x[:-1];b,f=solve(w,o,L);se=np.linalg.norm(w*s);upper=b+z*se;gap=upper-res.fun
  if upper<best[0]:best=(upper,w.copy(),b,se)
  if res.success and gap<=1e-6:success=1;break
  cuts.extend([f,-f])
 return best,success,it+1,gap
rows=[];checks=[];weights=[]
for width in [.9,.35,.12]:
 p=np.exp(-(X[:,0]-X[:,1])**2/(2*width**2));p/=p.sum()
 for n in [256,1024]:
  for rep in range(16):
   rng=np.random.default_rng(550000+n*1000+rep);N=rng.multinomial(n,p);o=N>0;k=o.sum();s=sig/np.sqrt(N[o]);err=rng.normal(0,s);zz=norm.ppf(1-.05/(2*k));
   for L in [1.,2.]:
    (half,w,b,se),ok,it,gap=cut(N,L);checks.append([width,n,rep,L,ok,it,gap,half,b,se]);weights.extend([[width,n,rep,L,int(j),float(a)] for j,a in zip(np.flatnonzero(o),w)])
    # strong same-class baseline: exact signed partial-ID LP with simultaneous cell bounds; nearest neighbor affine with exact support bias; clipped affine box via scalar frontier
    ni=np.argmin(D[:,o],axis=1);wn=np.bincount(ni,weights=c,minlength=k);bn,_=solve(wn,o,L);hn=bn+z*np.linalg.norm(wn*s)
    # optimize box-affine and use actual Lipschitz support function (recalibrate its bias)
    from scipy.optimize import minimize_scalar
    ac=np.abs(c[o]);nn=N[o];tm=np.max(ac/nn)
    def wbox(t):return np.sign(c[o])*np.minimum(ac,t*nn)
    def fbox(t):v=wbox(t);return np.abs(c[~o]).sum()+np.abs(c[o]-v).sum()+z*np.linalg.norm(v*s)
    r=minimize_scalar(fbox,bounds=(0,tm),method='bounded');wb=wbox(min([0,tm,r.x],key=fbox));bb,_=solve(wb,o,L);hb=bb+z*np.linalg.norm(wb*s)
    for task,f in fs.items():
     y=f[o]+err;truth=c@f;l=np.full(m,-1.);h=np.full(m,1.);l[o]=np.maximum(-1,y-zz*s);h[o]=np.minimum(1,y+zz*s);triv=(-abs(c).sum(),abs(c).sum());ints={}
     if np.any(l>h):ints['sharp_LP']=triv
     else:
      aa=linprog(c,A_ub=E,b_ub=np.full(len(E),L/3),bounds=list(zip(l,h)),method='highs');ab=linprog(-c,A_ub=E,b_ub=np.full(len(E),L/3),bounds=list(zip(l,h)),method='highs');ints['sharp_LP']=(aa.fun,-ab.fun) if aa.success and ab.success else triv
     for method,wt,ht in [('cutting_plane',w,half),('nearest_affine',wn,hn),('box_recalibrated',wb,hb)]:est=wt@y;ints[method]=(est-ht,est+ht)
     for method,(lo,hi) in ints.items():
      pr=lo>tau or hi< -tau;ne=lo>=-tau and hi<=tau;co=(pr and abs(truth)>tau) or (ne and abs(truth)<=tau);wr=(pr and abs(truth)<=tau) or (ne and abs(truth)>tau);rows.append([width,n,rep,L,task,method,truth,lo,hi,hi-lo,int(lo<=truth<=hi),int(co),int(wr)])
pd.DataFrame(rows,columns='width n rep L task method truth lo hi interval_width cover correct wrong'.split()).to_csv(P/'round2.csv',index=False);pd.DataFrame(checks,columns='width n rep L converged iterations gap half bias se'.split()).to_csv(P/'round2_solver.csv',index=False);pd.DataFrame(weights,columns='width n rep L cell weight'.split()).to_csv(P/'round2_weights.csv',index=False);print('rows',len(rows),'designs',len(checks),'seconds',time.time()-t0,flush=True)
