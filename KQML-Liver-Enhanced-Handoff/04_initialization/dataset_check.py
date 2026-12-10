"""P0 data intake check. Executes original preprocessing only; no training/evaluation."""
import json, hashlib, pathlib, sys
from importlib.metadata import version
import pandas as pd
import numpy as np
root=pathlib.Path(__file__).resolve().parents[1]
p=root/'09_datasets/raw/IndianLiverPatientDataset(ILPD).csv'
nb=json.loads((root/'20_source_code/kqml-liver(1).ipynb').read_text())
raw=pd.read_csv(p)
ns={}
def cell(i): exec(compile(''.join(nb['cells'][i]['source']),f'original_cell_{i}','exec'),ns)
cell(6)
df=raw.copy();df['Gender']=df.Gender.map({'Male':0,'Female':1});df['Sickness']=df.Sickness.replace(2,0)
ns.update(df=df.copy(),random_state=42,batch_size=32,seed=42)
cell(11)
matched={i for _,indices in ns['matching_indices'] for i in indices}; dropped=set(ns['drop_idx'])
post=ns['df']; after_drop=df.drop(ns['drop_idx'])
result={'id':'P0-DATA-001','scope':'data intake, legacy preprocessing only; no training or evaluation','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'shape':list(raw.shape),'columns':raw.columns.tolist(),'missing':raw.isna().sum().to_dict(),'raw_label_counts':raw.Sickness.value_counts().to_dict(),'raw_duplicate_extra':int(raw.duplicated().sum()),'raw_rows_in_duplicate_groups':int(raw.duplicated(keep=False).sum()),'feature_groups_conflicting_labels':int(df.groupby(list(df.columns[:-1]),dropna=False).Sickness.nunique().gt(1).sum()),'matches':ns['matching_indices'],'drop_idx':ns['drop_idx'],'matched_not_dropped':sorted(matched-dropped),'dropped_not_matched':sorted(dropped-matched),'dropped_label_counts':df.loc[ns['drop_idx'],'Sickness'].value_counts().to_dict(),'post_drop_duplicate_extra':int(after_drop.duplicated().sum()),'post_dedup_label_counts':post.Sickness.value_counts().to_dict(),'post_dedup_rows':len(post),'post_dedup_missing':post.isna().sum().to_dict(),'python':sys.version,'versions':{k:version(k) for k in ['numpy','pandas','scikit-learn','torch']}}
try:
    ns['torch'].manual_seed(42)
    for i in [13,15,17,19]:cell(i)
    keys=['train_split_df','val_split_df','test_df']; sets=[set(ns[k].index) for k in keys]
    result['preprocessing']={'status':'PASS','splits':{k:{'rows':len(ns[k]),'label_counts':ns[k].Sickness.value_counts().to_dict(),'index_sha256':hashlib.sha256(json.dumps(ns[k].index.tolist()).encode()).hexdigest()} for k in keys},'tensor_shapes':{k:list(ns[k].shape) for k in ['X_train','X_val','X_test']},'all_finite':all(bool(ns['torch'].isfinite(ns[k]).all()) for k in ['X_train','X_val','X_test']),'index_disjoint':not any(sets[i]&sets[j] for i in range(3) for j in range(i))}
except Exception as e: result['preprocessing']={'status':'FAIL','error':repr(e)}
(root/'04_initialization/dataset_check_results.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
