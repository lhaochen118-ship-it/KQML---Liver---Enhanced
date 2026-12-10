import os,copy,time
os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import numpy as np,pandas as pd,torch,sklearn
from torch import nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from scipy.stats import spearmanr
torch.set_num_threads(1);torch.set_default_dtype(torch.float64)
def data(f,s):
 r=np.random.default_rng(s)
 if f=='gaussian':
  means=r.normal(size=(10,64))*.65;y=r.integers(0,10,2400);x=means[y]+r.normal(size=(2400,64));a,b=np.arange(1600),np.arange(1600,2400)
 else:
  x,y=load_digits(return_X_y=True);a,b=train_test_split(np.arange(len(y)),test_size=.3,random_state=s,stratify=y)
 x=(x-x[a].mean(0))/np.maximum(x[a].std(0),.1);c=y[a];v=c.copy();m=r.random(len(a))<.3;v[m]=(c[m]+r.integers(1,10,m.sum()))%10
 return x[a],c,v,x[b],y[b]
def fit(x,y,s,track=False):
 torch.manual_seed(s);r=np.random.default_rng(s+999);net=nn.Sequential(nn.Linear(x.shape[1],64),nn.ReLU(),nn.Linear(64,64),nn.ReLU(),nn.Linear(64,10));o=torch.optim.Adam(net.parameters(),lr=.003);X=torch.tensor(x);Y=torch.tensor(y,dtype=torch.long);lt=np.full(len(y),31);prev=np.zeros(len(y),bool);snap=None
 for e in range(1,31):
  for b in np.array_split(r.permutation(len(y)),int(np.ceil(len(y)/128))):
   o.zero_grad();nn.functional.cross_entropy(net(X[b]),Y[b]).backward();o.step()
  if track:
   with torch.no_grad():ok=(net(X).argmax(1)==Y).numpy()
   lt[(lt==31)&prev&ok]=e;prev=ok
   if e==15:snap=copy.deepcopy(net)
 return net,lt,snap
def eg(net,x,y):
 X=torch.tensor(x,requires_grad=True);z=net(X);l=nn.functional.cross_entropy(z,torch.tensor(y,dtype=torch.long),reduction='none');g=torch.autograd.grad(l.sum(),X)[0]
 return z.detach().numpy(),l.detach().numpy(),z.softmax(1).max(1).values.detach().numpy(),g.detach().numpy()
def low(a,k):return np.argsort(a,kind='stable')[:k]
def high(a,k):return low(-a,k)
def jac(a,b):
 a,b=set(a),set(b);return len(a&b)/len(a|b) if a|b else np.nan
def score(g,S):return np.sqrt(np.maximum(0,np.einsum('ij,jk,ik->i',g,S,g)))
A=[];B=[];M=[];t=time.time()
for f in ['gaussian','digits']:
 for s in range(8):
  x,c,y,xt,yt=data(f,s);n,d=x.shape;r=np.random.default_rng(s+3000);_,lt,snap=fit(x,y,s,True);z,l,p,g=eg(snap,x,y);S=np.cov(x,rowvar=False,bias=True);early=low(lt,int(n*2/3));pool=early[high(l[early],int(len(early)*.2))];k=max(1,int(len(pool)*.2));conf=high(p[pool],k);base=np.linalg.norm(g[pool],axis=1);cov=score(g[pool],S);diag=score(g[pool],np.diag(np.diag(S)));ident=low(base,k);cut0=np.intersect1d(conf,ident)
  transforms={'uniform':10*np.eye(d),'permutation':np.eye(d)[r.permutation(d)],'mild':np.diag(r.permutation(np.geomspace(.5,2,d))),'wide':np.diag(r.permutation(np.geomspace(.1,10,d))),'rotation':np.linalg.qr(r.normal(size=(d,d)))[0]}
  for name,D in transforms.items():
   mod=copy.deepcopy(snap)
   with torch.no_grad():mod[0].weight.copy_(snap[0].weight@torch.tensor(np.linalg.inv(D)))
   zp,lp,pp,gp=eg(mod,x@D.T,y);Sp=D@S@D.T;v=np.linalg.norm(gp[pool],axis=1);cp=score(gp[pool],Sp);dp=score(gp[pool],np.diag(np.diag(Sp)));q=low(v,k);cut=np.intersect1d(conf,q)
   if name=='wide':wide=v
   A.append(dict(family=f,seed=s,transform=name,pool=len(pool),k=k,logit_max=np.max(abs(z-zp)),cov_rel=np.max(abs(cp-cov))/max(1e-15,np.max(cov)),j_euclid=jac(ident,q),j_cov=jac(low(cov,k),low(cp,k)),j_diag=jac(low(diag,k),low(dp,k)),j_cut=jac(cut0,cut),cut_base=len(cut0),cut_new=len(cut),precision_base=np.mean(c[pool[cut0]]!=y[pool[cut0]]) if len(cut0) else np.nan,precision_new=np.mean(c[pool[cut]]!=y[pool[cut]]) if len(cut) else np.nan,rho=spearmanr(base,v).statistic))
   for i in range(len(pool)):M.append(dict(family=f,seed=s,transform=name,index=int(pool[i]),noisy=int(c[pool[i]]!=y[pool[i]]),base_norm=base[i],transformed_norm=v[i],cov=cov[i],transformed_cov=cp[i],loss=l[pool[i]],confidence=p[pool[i]]))
  cand=high(p[pool],max(1,len(pool)//2));b=min(max(1,int(.02*n)),len(cand));sels={'none':np.array([],dtype=int),'euclid':pool[cand[low(base[cand],b)]],'wide_euclid':pool[cand[low(wide[cand],b)]],'covariance':pool[cand[low(cov[cand],b)]],'random':pool[r.choice(cand,b,replace=False)],'high_loss':pool[cand[high(l[pool[cand]],b)]]}
  for method,sel in sels.items():
   keep=np.ones(n,bool);keep[sel]=False;net,_,_=fit(x[keep],y[keep],s+100)
   with torch.no_grad():zz=net(torch.tensor(xt));yy=torch.tensor(yt,dtype=torch.long);acc=float((zz.argmax(1)==yy).double().mean());ll=float(nn.functional.cross_entropy(zz,yy))
   B.append(dict(family=f,seed=s,method=method,deleted=len(sel),precision=np.mean(c[sel]!=y[sel]) if len(sel) else np.nan,acc=acc,logloss=ll))
  print(f,s,'cut',len(cut0),'wide',A[-2]['j_euclid'],'acc',[(v['method'],round(v['acc'],3)) for v in B[-6:]],flush=True)
  pd.DataFrame(A).to_csv('invariance.csv',index=False);pd.DataFrame(B).to_csv('retrain.csv',index=False);pd.DataFrame(M).to_csv('candidate_scores.csv',index=False)
print('elapsed',time.time()-t,'versions',torch.__version__,sklearn.__version__,flush=True)
