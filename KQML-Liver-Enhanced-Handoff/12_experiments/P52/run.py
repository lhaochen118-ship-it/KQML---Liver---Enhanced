import numpy as np,pandas as pd,time,json,scipy
from scipy.stats import norm
from scipy.optimize import linprog,minimize_scalar,brentq
from scipy.integrate import quad
from scipy.spatial.distance import cdist
from pathlib import Path
P=Path(__file__).parent; start=time.time(); sig=.2; z=norm.ppf(.975); tau=.1

def bump(d,a=.7):
 v=d*d-a*a; out=np.zeros_like(v); ix=v>0;out[ix]=np.exp(-.25/v[ix]);return out
rows=[];info={}
for fam in ['gaussian','uniform']:
 if fam=='gaussian':
  hv=quad(lambda x:np.tanh(x)**2*norm.pdf(x),-10,10)[0];q=quad(lambda d:bump(np.array([d]))[0]*norm.pdf(d,scale=np.sqrt(2)),-14,14,points=[-.7,.7])[0]
 else:
  hv=quad(lambda x:np.tanh(x)**2/2,-1,1)[0];q=quad(lambda d:bump(np.array([d]))[0]*(2-abs(d))/4,-2,2,points=[-.7,0,.7])[0]
 info[fam]=dict(q=q,hvar=hv,sup_bound=.5/(q*hv))
 for dep in [0,.9,.99]:
  for n in [64,256]:
   p=2*norm.sf(.7/np.sqrt(2*(1-dep))) if fam=='gaussian' else (1-dep)*(2-.7)**2/4
   for rep in range(200):
    rng=np.random.default_rng(520000+n*1000+rep+(0 if fam=='gaussian' else 999999)); X=rng.normal(size=(n,4)) if fam=='gaussian' else rng.uniform(-1,1,(n,4))
    if fam=='gaussian':X[:,1]=dep*X[:,0]+np.sqrt(1-dep**2)*X[:,1]
    else:X[:,1]=np.where(rng.random(n)<dep,X[:,0],X[:,1])
    h=np.tanh(X[:,2])*np.tanh(X[:,3])/hv;g=bump(X[:,0]-X[:,1]);B=np.column_stack([np.ones(n),np.tanh(X),h]);A=np.linalg.pinv(B);assert np.linalg.norm((np.eye(6)-A@B)[-1])<1e-7
    half=z*sig*np.linalg.norm(A[-1]);noise=rng.normal(0,sig,n)
    for world in [0,1]:
     truth=.5*world;est=A[-1]@(.2*np.tanh(X[:,0])+truth*g*h/q+noise);lo,hi=est-half,est+half
     rows.append([fam,dep,n,rep,world,truth,lo,hi,int(np.count_nonzero(g)),.5*np.exp(n*np.log1p(-p)),int(lo<=truth<=hi),int(lo>=-tau and hi<=tau)])
pd.DataFrame(rows,columns='family dep n rep world truth lo hi hits error_lb cover negligible'.split()).to_csv(P/'hidden.csv',index=False);print('hidden',len(rows),info,flush=True)
# finite reference grid; signed coefficient, not full interaction norm
u=np.linspace(-1,1,7);X=np.array([(a,b) for a in u for b in u]);m=len(X);c=X[:,0]*X[:,1];c=c/np.sqrt(np.mean(c*c))/m;D=cdist(X,X,'cityblock');ed=np.argwhere(np.isclose(D,1/3));E=np.zeros((len(ed),m));E[np.arange(len(ed)),ed[:,0]]=1;E[np.arange(len(ed)),ed[:,1]]=-1
B=np.column_stack([np.ones(m),X,X[:,0]*X[:,1]]);fs={'null':.2*X[:,0],'pair':.65*X[:,0]*X[:,1],'hidden':.9*bump(X[:,0]-X[:,1])*(-X[:,0]*X[:,1])};print('truths',[(k,c@v,np.max(np.abs(E@v))*3) for k,v in fs.items()],flush=True);assert all(np.max(np.abs(E@v))*3<=2 and np.max(abs(v))<=1 for v in fs.values())
def weights(N):
 a=np.abs(c);o=N>0; nn=N[o];tm=np.max(a[o]/nn)
 def calc(t):
  w=np.sign(c)*np.minimum(a,t*N);return w,np.sum(np.abs(c-w)),sig*np.sqrt(np.sum(w[o]**2/nn))
 def fold(b,s):return b if s<1e-14 else brentq(lambda r:norm.cdf((r-b)/s)-norm.cdf((-r-b)/s)-.95,0,b+4*s+1e-12)
 out=[]
 for method in ['affine_box','folded_box']:
  def obj(t):
   _,b,s=calc(t);return b+z*s if method=='affine_box' else fold(b,s)
  res=minimize_scalar(obj,bounds=(0,tm),method='bounded',options={'xatol':1e-10});opt=min([0,tm,res.x],key=obj);w,b,s=calc(opt);out.append((method,w,obj(opt),b,s))
 return out
rr=[];wwlog=[];fallback=0
for width in [.9,.35,.12]:
 p=np.exp(-(X[:,0]-X[:,1])**2/(2*width**2));p/=p.sum()
 for n in [64,256]:
  for rep in range(60):
   rng=np.random.default_rng(530000+n*1000+rep);N=rng.multinomial(n,p);o=N>0;k=o.sum();se=sig/np.sqrt(N[o]);e=rng.normal(0,se);wl=weights(N);cq=c@B;Bw=B[o]*np.sqrt(N[o,None]);ww=(cq@np.linalg.pinv(Bw))*np.sqrt(N[o]);seols=sig*np.sqrt(np.sum(ww**2/N[o]));estimable=np.linalg.norm(cq-cq@np.linalg.pinv(Bw)@Bw)<1e-8
   for method,w,half,b,s in wl:wwlog.append([width,n,rep,method,half,b,s,k])
   for task,f in fs.items():
    truth=c@f;y=f[o]+e;zz=norm.ppf(1-.05/(2*k));l=np.full(m,-1.);h=np.full(m,1.);l[o]=np.maximum(-1,y-zz*se);h[o]=np.minimum(1,y+zz*se);trivial=(-abs(c).sum(),abs(c).sum());bad=np.any(l>h)
    def box(l,h):return np.where(c>0,c*l,c*h).sum(),np.where(c>0,c*h,c*l).sum()
    ints={'OLS_naive':(ww@y-z*seols,ww@y+z*seols) if estimable else trivial,'cell_box':trivial if bad else box(l,h)}
    for L,tag in [(2.,'sharp_LP'),(.15,'wrong_LP')]:
     lo=np.max(l[None,:]-L*D,axis=1);hi=np.min(h[None,:]+L*D,axis=1);fail=bad or np.any(lo>hi+1e-10)
     if L==2:ints['McShane']=trivial if fail else box(lo,hi)
     if fail:ints[tag]=trivial;fallback+=1
     else:
      aa=linprog(c,A_ub=E,b_ub=np.full(len(E),L/3),bounds=list(zip(l,h)),method='highs');bb=linprog(-c,A_ub=E,b_ub=np.full(len(E),L/3),bounds=list(zip(l,h)),method='highs');ints[tag]=(aa.fun,-bb.fun) if aa.success and bb.success else trivial;fallback+=int(not aa.success or not bb.success)
    for method,w,half,_,_ in wl:est=w[o]@y;ints[method]=(est-half,est+half)
    for method,(lo,hi) in ints.items():
     pr=lo>tau or hi< -tau;ne=lo>=-tau and hi<=tau;correct=(pr and abs(truth)>tau) or (ne and abs(truth)<=tau);wrong=(pr and abs(truth)<=tau) or (ne and abs(truth)>tau)
     rr.append([width,n,rep,task,method,truth,lo,hi,hi-lo,int(lo<=truth+1e-9 and hi>=truth-1e-9),int(correct),int(wrong),k])
pd.DataFrame(rr,columns='width n rep task method truth lo hi interval_width cover correct wrong cells'.split()).to_csv(P/'intervals.csv',index=False);pd.DataFrame(wwlog,columns='width n rep method half bias se cells'.split()).to_csv(P/'weights.csv',index=False);print('intervals',len(rr),'fallback',fallback,flush=True)
# conditional testing, fixed candidate bank, no labels
ar=[];sel=[]
for mix in [0.,.02,.2]:
 for ratio in [1,5]:
  for rep in range(30):
   rng=np.random.default_rng(540000+rep);pool=rng.normal(size=(512,4));rare=rng.random(512)<mix;pool[:,1]=np.where(rare,pool[:,1],.99*pool[:,0]+np.sqrt(1-.99**2)*pool[:,1]);cost=np.where(rare,ratio,1);d=pool[:,0]-pool[:,1];h=np.tanh(pool[:,2])*np.tanh(pool[:,3]);a=np.stack([bump(d,.7)*h,bump(d,1.1)*h,bump(d,.7)*h*(d>0)],axis=1);bank=a[:,:2]**2;F=np.column_stack([np.ones(512),np.tanh(pool),h]);base=rng.normal(size=(64,4));base[:,1]=.99*base[:,0]+np.sqrt(1-.99**2)*base[:,1];FB=np.column_stack([np.ones(64),np.tanh(base),np.tanh(base[:,2])*np.tanh(base[:,3])]);V0=np.linalg.inv(FB.T@FB+1e-6*np.eye(6));rs=rng.random(len(pool))
   for policy in ['random','target_c','mean_disagreement','robust_min','oracle_0','oracle_2']:
    left=16;chosen=[];V=V0.copy();inf=np.zeros(2)
    while left>=1:
     av=cost<=left;av[chosen]=False
     if not av.any():break
     if policy=='random':score=rs
     elif policy=='target_c':v=F@V;score=v[:,-1]**2/(1+np.sum(v*F,axis=1))/cost
     elif policy=='mean_disagreement':score=bank.mean(1)/cost
     elif policy=='robust_min':score=(np.min(inf+bank,axis=1)-np.min(inf))/cost
     else:score=a[:,int(policy[-1])]**2/cost
     i=int(np.argmax(np.where(av,score,-np.inf)));chosen.append(i);left-=cost[i];inf+=bank[i];v=V@F[i];V-=np.outer(v,v)/(1+F[i]@v)
    for j in range(3):
     sq=np.sum(a[chosen,j]**2);ar.append([mix,ratio,rep,policy,j,len(chosen),16-left,int(rare[chosen].sum()),int(np.count_nonzero(a[:,j])),sq,norm.cdf(-np.sqrt(sq)/(2*sig))])
    sel.append([mix,ratio,rep,policy,','.join(map(str,chosen))])
pd.DataFrame(ar,columns='mix cost_ratio rep policy alternative selected spent rare_selected pool_nonzero squared_separation bayes_error'.split()).to_csv(P/'acquisition.csv',index=False);pd.DataFrame(sel,columns='mix cost_ratio rep policy indices'.split()).to_csv(P/'selected.csv',index=False)
meta=dict(hidden_rows=len(rows),interval_rows=len(rr),policy_runs=len(sel),fallback_count=fallback,normalization=info,wall_seconds=time.time()-start,numpy=np.__version__,scipy=scipy.__version__);(P/'meta.json').write_text(json.dumps(meta,indent=2));print(meta,flush=True)
