from run import *
from scipy.stats import chi2
from scipy.special import gammaln
def lc(n,k):return gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
def fastpm(lo,hi,na,nb,t):
 k=np.arange(lo,hi+1);p=np.exp(lc(na,k)+lc(nb,t-k)-lc(na+nb,t));return p/p.sum()
for na,nb,t in [(32,41,20),(80,120,170),(1024,1024,512)]:
 lo=max(0,t-nb);hi=min(na,t);assert np.max(abs(fastpm(lo,hi,na,nb,t)-hypergeom.pmf(np.arange(lo,hi+1),na+nb,t,na)))<1e-10
from fractions import Fraction
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier,HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score,brier_score_loss
from sklearn.neighbors import NearestNeighbors

def exact_strat(y,n):
 y=y.reshape(-1,9);n=n.reshape(-1,9);out=[]
 for a,b in P:
  dist=np.array([1.]);off=0;obs=0
  for ya,yb,na,nb in zip(y[:,a],y[:,b],n[:,a],n[:,b]):
   if na==0 or nb==0:continue
   t=ya+yb;lo=max(0,t-nb);hi=min(na,t);pm=fastpm(lo,hi,na,nb,t);dist=np.convolve(dist,pm);off+=lo;obs+=ya
  assert abs(dist.sum()-1)<1e-8;out.append(min(1.,float(dist[max(0,obs-off):].sum())))
 return np.array(out)
def evalstrat(y,n):
 yy=y.reshape(-1,9);nn=n.reshape(-1,9);ps=exact_strat(y,n);pnaive=pv(yy.sum(0),nn.sum(0),P);fp=chi2.sf(-2*np.log(np.maximum(np.array([pv(a,b,P) for a,b in zip(yy,nn)]),1e-300)).sum(0),2*len(yy));return dict(strat_holm=holm(ps,D),strat_union=8*ps[adj].min(axis=1).max()<=.05,fisher_holm=holm(fp,D),naive_holm=holm(pnaive,D),naive_union=8*pnaive[adj].min(axis=1).max()<=.05)
r=[]
for a in pd.read_csv(O/'high.csv',keep_default_na=False).itertuples():
 y=np.fromstring(a.counts,sep=';',dtype=int);n=np.fromstring(a.ncell,sep=';',dtype=int);r.append(dict(d=a.d,task=a.task,N=a.N,rep=a.rep,**evalstrat(y,n)))
pd.DataFrame(r).to_csv(O/'strat_replay.csv',index=False);pd.DataFrame(r).groupby(['d','task','N']).mean(numeric_only=True).to_csv(O/'strat_replay_summary.csv')
# Fresh Simpson adversarial null: conditional p additive, marginal p a known nonadditive cycle.
rng=np.random.default_rng(54003);r=[];target=.05+.9*cyc/9;z=.1*(x.sum(1)-2);lo=expit(z-4);hi=expit(z+4);w=(target-lo)/(hi-lo);assert np.min(w)>0 and np.max(w)<1 and np.max(abs(w*hi+(1-w)*lo-target))<1e-12
for task in ['confounded_null','replicated_cycle','weak_replicated','rare_cycle']:
 for N in [512,2048,8192]:
  for rep in range(40):
   if task=='confounded_null':p=np.r_[lo,hi];prob=np.r_[1-w,w]/9
   elif task=='replicated_cycle':p=np.r_[expit(logit(target)-.5),expit(logit(target)+.5)];prob=np.ones(18)/18
   elif task=='weak_replicated':p=np.r_[.35+.3*cyc/9,.35+.3*cyc/9];prob=np.ones(18)/18
   else:p=np.r_[expit(z),target];prob=np.r_[np.ones(9)*.98/9,np.ones(9)*.02/9]
   n=rng.multinomial(N,prob);y=rng.binomial(n,p);r.append(dict(task=task,N=N,rep=rep,counts=';'.join(map(str,y)),ncell=';'.join(map(str,n)),**evalstrat(y,n)))
  print(task,N,flush=True)
df=pd.DataFrame(r);df.to_csv(O/'strat_fresh.csv',index=False);df.groupby(['task','N'])[['strat_holm','strat_union','fisher_holm','naive_holm','naive_union']].mean().to_csv(O/'strat_fresh_summary.csv')
# Deterministic model audit: finite query surfaces, no population inference.
root=O.parents[1];data=pd.read_csv(next((root/'09_datasets/raw').glob('*.csv')));data.Gender=data.Gender.map({'Male':0,'Female':1});data.Sickness=data.Sickness.replace(2,0);cols=data.columns[:-1];spl=pd.read_csv(root/'12_experiments/P1/splits.csv');audit=json.load(open(root/'12_experiments/P1/audit.json'));keys=pd.util.hash_pandas_object(data[cols],index=False);protected=set(keys.loc[audit['holdout']]);rows=[];mr=[]
for seed in range(42,47):
 s=spl[(spl.seed==seed)&(spl.policy=='include_excluded')];tr=s[s.role=='train'].row.to_numpy();va=s[s.role=='val'].row.to_numpy();assert not (set(keys.loc[tr])|set(keys.loc[va]))&protected
 pre=make_pipeline(SimpleImputer(strategy='median'),StandardScaler()).fit(data.loc[tr,cols]);a=pre.transform(data.loc[tr,cols]);b=pre.transform(data.loc[va,cols]);y=data.Sickness.loc[tr];v=data.Sickness.loc[va];nn=NearestNeighbors(n_neighbors=2).fit(a);threshold=np.quantile(nn.kneighbors(a)[0][:,1],.95);nn1=NearestNeighbors(n_neighbors=1).fit(a)
 for name,model in [('logistic',LogisticRegression(max_iter=2000)),('rf',RandomForestClassifier(n_estimators=100,min_samples_leaf=5,random_state=seed,n_jobs=1)),('hgb',HistGradientBoostingClassifier(max_iter=100,min_samples_leaf=15,random_state=seed))]:
  model.fit(a,y);p=model.predict_proba(b)[:,1];mr.append(dict(seed=seed,model=name,auc=roc_auc_score(v,p),brier=brier_score_loss(v,p)))
  for i,j in [(2,3),(5,6),(8,9)]:
   q1=np.quantile(a[:,i],[.2,.5,.8]);q2=np.quantile(a[:,j],[.2,.5,.8]);
   for ai in np.linspace(0,len(a)-1,5,dtype=int):
    grid=np.tile(a[ai],(9,1));grid[:,i]=q1[x[:,0]];grid[:,j]=q2[x[:,1]];p=model.predict_proba(grid)[:,1];dist=nn1.kneighbors(grid)[0].ravel();ids=np.flatnonzero(p[P[:,0]]-p[P[:,1]]>1e-10);W=solve(D[ids]);W2=solve(D[np.flatnonzero(np.sqrt(p[P[:,0]])-np.sqrt(p[P[:,1]])>1e-10)]);assert (W is None)==(W2 is None)
    if W is not None:
     ix=ids[W[0]];ww=[Fraction(float(t)).limit_denominator(100000) for t in W[1]];assert sum(ww)==1 and all(sum(w*int(t) for w,t in zip(ww,D[ix,k]))==0 for k in range(D.shape[1]));wit=json.dumps([(int(P[z,0]),int(P[z,1]),str(w)) for z,w in zip(ix,ww)])
    else:wit='[]'
    rows.append(dict(seed=seed,model=name,pair=f'{cols[i]}/{cols[j]}',anchor=int(tr[ai]),witness=W is not None,all_near=bool((dist<=threshold).all()),near_fraction=float((dist<=threshold).mean()),max_distance=dist.max(),threshold=threshold,witness_details=wit,p=';'.join(map(str,p))))
pd.DataFrame(rows).to_csv(O/'model_audit.csv',index=False);pd.DataFrame(rows).groupby('model')[['witness','all_near','near_fraction']].mean().to_csv(O/'model_audit_summary.csv');pd.DataFrame(mr).to_csv(O/'model_metrics.csv',index=False)
