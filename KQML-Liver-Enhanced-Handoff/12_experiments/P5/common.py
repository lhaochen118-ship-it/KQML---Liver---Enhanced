import numpy as np
from scipy.special import ndtr
from scipy.stats import f,t
P=12; GROUPS=[np.array([9,10]),np.array([11])]; THETA=np.array([0,.4,.25,-.3,0,.2,0,0,0,.8,.6,0]); SIG=.25; TAU=.1

def draw(rng,n,rho,dgp):
    z=rng.normal(size=(n,4)); z[:,1]=rho*z[:,0]+np.sqrt(1-rho*rho)*z[:,1]
    if dgp=='copula': z=2*ndtr(z)-1
    return z

def design(x,dgp):
    if dgp=='gaussian': a=x; b=(x*x-1)/np.sqrt(2)
    else: a=x*np.sqrt(3); b=(3*x*x-1)*np.sqrt(5)/2
    return np.column_stack([np.ones(len(x)),a,b,a[:,0]*a[:,1],b[:,0]*a[:,1],a[:,2]*a[:,3]])
ang=np.linspace(0,2*np.pi,256,endpoint=False); circ=np.stack([np.cos(ang),np.sin(ang)])
def bounds(center,cov,r,mode='ellipse'):
    k=len(center); a=np.linalg.norm(center); eig, U=np.linalg.eigh(cov); rad=r*np.sqrt(max(eig[-1],0))
    if mode=='triangle' or k==1:return max(0,a-rad),a+rad
    L=U@np.diag(np.sqrt(np.maximum(eig,0))); vals=np.linalg.norm(center[:,None]+r*L@circ,axis=0); gap=rad*np.pi/len(ang)
    lo=0 if center@np.linalg.solve(cov,center)<=r*r else max(0,vals.min()-gap)
    return lo,vals.max()+gap

def fit(X,y):
    if np.linalg.matrix_rank(X)<X.shape[1]:raise ValueError('rank deficient')
    q,r=np.linalg.qr(X,mode='reduced'); ri=np.linalg.inv(r); b=ri@(q.T@y); V=ri@ri.T; s=np.linalg.norm(y-X@b)/np.sqrt(len(y)-len(b)); return b,V,s

def interval_stats(lo,hi,true):
    decl=1 if lo>TAU else -1 if hi<TAU else 0; truth=1 if true>TAU else -1
    return int(lo<=true<=hi), int(decl!=0 and decl!=truth), int(decl==truth),int(decl==0)
