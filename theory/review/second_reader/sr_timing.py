import sys, time
sys.path.insert(0,'/home/user/KQML---Liver---Enhanced/theory/review/second_reader')
import numpy as np, sr_engine as E
from sr_validate import rand_circuit, params_for
rng=np.random.default_rng(1)
for m,L in [(5,2),(6,2),(6,3),(7,2),(5,4),(8,1),(8,2)]:
    layers=rand_circuit(rng,m,L,["cz","cnot","hcz"])
    kf,params=params_for(rng,m,L,True,True)
    t=time.time(); E.exact_terms_modp(m,layers,{0:"Z"},True,True,kf,params,E.PRIMES[0]); t1=time.time()-t
    t=time.time(); E.float_anova(m,layers,{0:"Z"},True,True,kf,params); t2=time.time()-t
    t=time.time(); E.path_terms_and_mean(m,layers,{0:"Z"},True,True); t3=time.time()-t
    t=time.time(); [E.path_max_count(m,layers,{0:"Z"},True,True,q) for q in range(m)]; t4=time.time()-t
    print(m,L,f"modp {t1:.1f}s float {t2:.1f}s path {t3:.2f}s maxcnt {t4:.2f}s",flush=True)
