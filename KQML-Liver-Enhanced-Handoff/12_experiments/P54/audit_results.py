import pandas as pd,numpy as np
from pathlib import Path
from scipy.stats import binomtest
O=Path(__file__).resolve().parent
rng=np.random.default_rng(54004);out=[]
def paired(df,keys,comparisons):
 for key,g in df.groupby(keys,dropna=False):
  for a,b in comparisons:
   x=g[a].to_numpy(int)-g[b].to_numpy(int);bs=x[rng.integers(0,len(x),(5000,len(x)))].mean(1);plus=(x==1).sum();minus=(x==-1).sum();out.append(dict(regime=str(key),method=a,control=b,n=len(x),delta=x.mean(),boot_low=np.quantile(bs,.025),boot_high=np.quantile(bs,.975),win=plus,loss=minus,mcnemar_exact=binomtest(plus,plus+minus,.5).pvalue if plus+minus else 1.))
g=pd.read_csv(O/'grid.csv');paired(g,['design','task','N'],[('cross','holm'),('cross','union_adj'),('split20','cross')]);h=pd.read_csv(O/'high.csv',keep_default_na=False).merge(pd.read_csv(O/'strat_replay.csv',keep_default_na=False),on=['d','task','N','rep'],validate='one_to_one');paired(h,['d','task','N'],[('strat_union','holm'),('strat_union','cross'),('strat_union','strat_holm'),('strat_union','naive_union')]);pd.DataFrame(out).to_csv(O/'paired.csv',index=False)
