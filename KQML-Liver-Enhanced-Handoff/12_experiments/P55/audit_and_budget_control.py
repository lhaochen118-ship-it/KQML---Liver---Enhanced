from pathlib import Path
import pandas as pd,numpy as np,json,hashlib,zipfile,platform,sys,subprocess
from scipy.stats import t
r=Path.cwd(); p=r/'12_experiments/P55'
a=pd.read_csv(p/'a_metrics.csv'); b=pd.read_csv(p/'b_summary.csv');
# paired shift differences, descriptive t intervals
out=[]
for noise in [0,.15]:
 z=a.query("world=='shortcut' and env=='shift' and k==16 and noise==@noise").pivot(index='seed',columns='method',values='ba')
 for m in z.columns:
  d=z.grouped-z[m];h=t.ppf(.975,len(d)-1)*d.std(ddof=1)/np.sqrt(len(d));out.append(dict(noise=noise,comparator=m,delta=d.mean(),lo=d.mean()-h,hi=d.mean()+h))
pd.DataFrame(out).to_csv(p/'a_paired.csv',index=False)
# budget fairness negative control: known design proportional uses all labels; same DGP; independent fresh RNG, no pilot
rows=[];w=np.array([.30,.23,.16,.12,.08,.06,.035,.015]);w/=w.sum();base=np.full((8,4),.25);het=np.full((8,4),.03);het[[0,2,4,6],np.arange(4)]=[.95,.85,.95,.95];rare=np.full((8,4),.02);rare[[4,5,6,7],np.arange(4)]=.98
for j,(world,q) in enumerate({'homogeneous':base,'heterogeneous':het,'rare':rare,'pilot_mismatch':het}.items()):
 mu=.15*q*np.array([1,-1,1,-1]);truth=w@mu;var=q-mu**2
 for budget in [160,400]:
  for method,prop in [('all_budget_proportional',w),('all_budget_equal',np.ones(8)/8)]:
   raw=prop*(budget-8);n=np.floor(raw).astype(int)+1;n[np.argsort(-(raw-np.floor(raw)))[:budget-n.sum()]]+=1
   for rep in range(200):
    rng=np.random.default_rng(590000+j*10000+budget*10+rep);est=np.zeros(4)
    for h,m in enumerate(n):
     u=rng.random((m,4));d=np.where(u<(q[h]+mu[h])/2,1,np.where(u<q[h],-1,0));est+=w[h]*d.mean(0)
    for k in range(4):rows.append(dict(world=world,budget=budget,rep=rep,method=method,target=k,err=est[k]-truth[k],est=est[k],truth=truth[k],exact_var=np.sum(w*w*var[:,k]/n)))
f=pd.DataFrame(rows);f.to_csv(p/'b_all_budget.csv',index=False);s=f.assign(sq=f.err**2).groupby(['world','budget','method','target']).agg(mse=('sq','mean'),var=('exact_var','mean')).reset_index();s['rmse']=s.mse**.5;s=s.groupby(['world','budget','method']).agg(worst_rmse=('rmse','max'),worst_var=('var','max')).reset_index();s.to_csv(p/'b_all_budget_summary.csv',index=False);print(s.to_string(index=False));print(pd.read_csv(p/'a_paired.csv').to_string(index=False))
# Machine-read inventory; parse all textual files and CSV rows without interpreting every cell manually
records=[]
for f in sorted(r.rglob('*')):
 if not f.is_file():continue
 rel=str(f.relative_to(r)); ext=f.suffix.lower();entry={'file':rel,'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'inspection':'bytes/hash'}
 try:
  if ext in {'.md','.py','.log','.txt','.tsv','.csv','.json','.ipynb'}:
   s=f.read_text(encoding='utf-8-sig');entry['lines']=len(s.splitlines());entry['inspection']='decoded text';
   if ext in {'.json','.ipynb'}:json.loads(s);entry['inspection']='decoded and JSON parsed'
 except Exception as e:entry['error']=str(e)
 records.append(entry)
pd.DataFrame(records).to_csv(p/'input_inventory.csv',index=False)
(p/'environment.txt').write_text(platform.platform()+'\n'+sys.version+'\n'+subprocess.check_output([sys.executable,'-m','pip','show','numpy','pandas','scipy','scikit-learn'],text=True))
