import numpy as np,pandas as pd, math,json,sys
from sklearn.datasets import load_breast_cancer,load_wine,load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression,Ridge
from sklearn.metrics import accuracy_score,mean_squared_error
from pathlib import Path
# Exact relevant function transcribed from official run_experiment.py blob 3956b08d16c72a0af83aa27f134518d9f6c33fa2.
def pearson(df, ascending):
    correlation = df.corr(method='pearson')
    last_column_correlation = correlation.iloc[:, -1]
    last_column_correlation = last_column_correlation.drop(last_column_correlation.index[last_column_correlation == 1])
    sorted_correlation = last_column_correlation.abs().sort_values(ascending=ascending)
    sorted_columns = sorted_correlation.index
    return sorted_columns

def mask(d,cols,mu):
    d=d.copy();d.loc[:,cols]=mu.loc[cols].to_numpy();return d

def jac(a,b):return len(set(a)&set(b))/len(set(a)|set(b))

def run():
    rows=[]; effects=[]
    for name,load,reg in [('breast_cancer',load_breast_cancer,False),('wine',load_wine,False),('diabetes',load_diabetes,True)]:
        ds=load(as_frame=True); X=ds.data.copy();y=ds.target.copy();df=X.assign(__target__=y);p=X.shape[1];k=max(1,p//4)
        for seed in list(range(30))+[42]:
            tr,te=train_test_split(df.index,test_size=.2,random_state=seed)
            train=df.loc[tr];test=df.loc[te];mu=X.loc[tr].mean()
            model=make_pipeline(StandardScaler(),Ridge(alpha=1) if reg else LogisticRegression(max_iter=2000));model.fit(X.loc[tr],y.loc[tr]);rng=np.random.default_rng(seed+11000)
            def score(cols):
                pred=model.predict(mask(X.loc[te],cols,mu));return mean_squared_error(y.loc[te],pred)/np.var(y.loc[tr]) if reg else accuracy_score(y.loc[te],pred)
            perms=[rng.permutation(y.loc[te].to_numpy()) for _ in range(20)]
            for direction,asc in [('most',False),('least',True)]:
                full=list(pearson(df,asc)[:k]); clean=list(pearson(train,asc)[:k]);assert '__target__' not in full+clean
                a,b=score(full),score(clean);effects.append(dict(dataset=name,seed=seed,direction=direction,p=p,k=k,full_train_jaccard=jac(full,clean),full_score=a,train_score=b,full_minus_train=a-b,metric='NMSE' if reg else 'accuracy'))
                for rep,yp in enumerate(perms):
                    altered=df.copy();altered.loc[te,'__target__']=yp
                    changed=list(pearson(altered,asc)[:k]);control=list(pearson(altered.loc[tr],asc)[:k]);assert clean==control
                    rows.append(dict(dataset=name,seed=seed,direction=direction,rep=rep,full_changed=set(changed)!=set(full),full_jaccard=jac(changed,full),train_changed=set(control)!=set(clean)))
    pd.DataFrame(rows).to_csv('permutation_audit.csv',index=False);pd.DataFrame(effects).to_csv('mask_effects.csv',index=False)
    r=pd.DataFrame(rows); e=pd.DataFrame(effects)
    rs=r.groupby(['dataset','direction']).agg(n=('rep','size'),changed=('full_changed','sum'),mean_jaccard=('full_jaccard','mean'),train_changed=('train_changed','sum')).reset_index();rs.to_csv('permutation_summary.csv',index=False)
    e['abs_diff']=e.full_minus_train.abs();e['different_mask']=e.full_train_jaccard<1
    es=e.groupby(['dataset','direction']).agg(n=('seed','size'),different_masks=('different_mask','sum'),mean_jaccard=('full_train_jaccard','mean'),mean_signed_diff=('full_minus_train','mean'),mean_abs_diff=('abs_diff','mean'),max_abs_diff=('abs_diff','max')).reset_index();es.to_csv('effect_summary.csv',index=False)
    print(rs.to_string(index=False));print(es.to_string(index=False))
    fixture=pd.DataFrame({'perfect':[0.,1.,2.,3.],'other':[0.,1.,0.,1.],'target':[0.,1.,2.,3.]});rank=pearson(fixture,True);err=None
    try:
        for num in range(1,len(fixture.columns)): _=rank[num-1]
    except IndexError as x:err=type(x).__name__
    # upstream random branch floor(degree * len(train_set.columns)); excludes target in combinations
    out={'fixture_rank':list(rank),'perfect_corr':float(fixture.corr().loc['perfect','target']),'single_loop_error':err,'random_degree_0.5_p_5':math.floor(.5*(5+1)), 'correct_floor_0.5_p_5':math.floor(.5*5),'random_degree_1_p_5':math.floor(1*(5+1)), 'combinations_at_degree_1':math.comb(5,6),'A_all_datasets_changed':bool((r.groupby('dataset').full_changed.sum()>0).all()),'A_train_control':int(r.train_changed.sum()),'B':err=='IndexError'}
    Path('contract_checks.json').write_text(json.dumps(out,indent=2));print(out)
if __name__=='__main__':run()
