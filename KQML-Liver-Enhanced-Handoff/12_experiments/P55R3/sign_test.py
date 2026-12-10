import numpy as np,pandas as pd
from scipy.stats import binom
from pathlib import Path
p=Path(__file__).parent
rows=[]; rng=np.random.default_rng(9831)
for n in [64,256,2048]:
 for q in [0,.01,.05,.25,1]:
  k=np.arange(n+1); pk=binom.pmf(k,n,q/4); err=binom.cdf((k-1)//2,k,.8)+.5*(k%2==0)*binom.pmf(k//2,k,.8)
  K=rng.binomial(n,q/4,5000); T=rng.binomial(K,.8); mistakes=(2*T<K)+.5*(2*T==K); rows.append(dict(n=n,q=q,expected_k=n*q/4,p_no_joint=(1-q/4)**n,exact_error=np.dot(pk,err),empirical_error=mistakes.mean(),replicates=len(K)))
pd.DataFrame(rows).to_csv(p/'sign_test.csv',index=False)
