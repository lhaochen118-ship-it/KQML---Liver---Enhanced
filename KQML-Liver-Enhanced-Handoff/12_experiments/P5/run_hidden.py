import time,itertools,json
import pandas as pd,numpy as np
from scipy.stats import norm,f
from common import *
start=time.perf_counter();rows=[]; q=2*norm.sf(1/np.sqrt(2))
for n,rho,rep in itertools.product([64,256,1024],[.9,.99,.999],range(500)):
    rng=np.random.default_rng(57000+rep);x=draw(rng,n,rho,'gaussian');X=design(x,'gaussian');event=abs(x[:,0]-x[:,1])>1;noise=SIG*rng.normal(size=n);y0=X@THETA+noise;y1=y0+event*x[:,2]*x[:,3]/q
    for world,y,true in [('null',y0,0.),('hidden',y1,1.)]:
        b,V,s=fit(X,y);rad=s*np.sqrt(f.ppf(.975,1,n-P));lo,hi=bounds(b[GROUPS[1]],V[np.ix_(GROUPS[1],GROUPS[1])],rad);cv,e,r,a=interval_stats(lo,hi,true);rows.append([n,rho,rep,world,int(event.sum()),lo,hi,cv,e,r,int(hi<TAU)])
d=pd.DataFrame(rows,columns='n rho rep world event_count lo hi coverage wrong resolved negligible'.split());d.to_csv('hidden_metrics.csv',index=False);s=d.groupby(['n','rho','world']).agg(no_hits=('event_count',lambda x:np.mean(x==0)),coverage=('coverage','mean'),wrong=('wrong','mean'),negligible=('negligible','mean')).reset_index();s['p_observed']=2*norm.sf(1/np.sqrt(2*(1-s.rho)));s['testing_error_lower']=.5*np.exp(s.n*np.log1p(-s.p_observed));s['q_event']=q;s.to_csv('hidden_summary.csv',index=False);json.dump({'seconds':time.perf_counter()-start,'paired_datasets':4500,'fits':9000,'Q_event':q},open('hidden_meta.json','w'));print(s.round(5).to_string(index=False))
