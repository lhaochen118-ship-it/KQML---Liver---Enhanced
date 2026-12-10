"""P0 component smoke only; no original patient data, no training or research metrics."""
import json, pathlib, importlib, time, sys, traceback, platform
from importlib.metadata import version, PackageNotFoundError
root=pathlib.Path(__file__).resolve().parents[1]
nb=json.loads((root/'20_source_code/kqml-liver(1).ipynb').read_text())
results={}
def check(name, f):
    t=time.perf_counter()
    try: results[name]={'status':'PASS','details':f(),'seconds':round(time.perf_counter()-t,3)}
    except Exception as e: results[name]={'status':'FAIL','error':repr(e),'traceback':traceback.format_exc(),'seconds':round(time.perf_counter()-t,3)}
    print(name,results[name]['status'],flush=True)
def cell(i,ns): exec(compile(''.join(nb['cells'][i]['source']),f'original_cell_{i}','exec'),ns)
def compile_cells():
    ids=[i for i,c in enumerate(nb['cells']) if c['cell_type']=='code' and i not in range(0,5)]
    for i in ids: compile(''.join(nb['cells'][i]['source']),f'original_cell_{i}','exec')
    return {'compiled_cells':ids,'excluded_shell_cells':[0,1,2,3,4]}
check('syntax',compile_cells)
ns={}
check('core_imports',lambda: cell(6,ns))
def prep():
    np,pd,torch=ns['np'],ns['pd'],ns['torch']; rng=np.random.default_rng(42)
    df=pd.DataFrame(rng.normal(size=(120,10)),columns=[f'x{i}' for i in range(10)])
    df.loc[0,'x0']=np.nan; df['Sickness']=np.tile([0,1],60)
    ns.update(df=df,random_state=42,batch_size=32,seed=42); torch.manual_seed(42)
    for i in [13,15,17,19]:cell(i,ns)
    shapes={k:list(ns[k].shape) for k in ['X_train','X_val','X_test','y_train','y_val','y_test']}
    for k in ['X_train','X_val','X_test']: assert ns[k].shape[1]==15 and torch.isfinite(ns[k]).all()
    sets=[set(ns[k].index) for k in ['train_split_df','val_split_df','test_df']]; assert not any(sets[i]&sets[j] for i in range(3) for j in range(i))
    return {'shapes':shapes,'synthetic_rows':120,'split_index_overlap':False}
check('original_preprocessing_synthetic',prep)
def focal():
    torch=ns['torch']; cell(28,ns)
    logits=torch.tensor([[-1.0],[0.5],[2.0]],requires_grad=True); y=torch.tensor([[0.],[1.],[1.]])
    loss=ns['BinaryFocalLoss']()(torch.sigmoid(logits),y); loss.backward()
    assert loss.ndim==0 and torch.isfinite(loss) and torch.isfinite(logits.grad).all()
    return {'loss':float(loss.detach()),'gradient':logits.grad.tolist(),'scope':'legacy loss only; no ENS correction'}
check('original_focal_backward',focal)
def dep(name):
    try: m=importlib.import_module(name); return {'version':getattr(m,'__version__','unknown')}
    except ImportError: raise
for name in ['kan','pennylane']: check('import_'+name,lambda name=name:dep(name))
def full():
    if any(results['import_'+k]['status']!='PASS' for k in ['kan','pennylane']): return None
    cell(5,ns); cell(22,ns); cell(30,ns); torch=ns['torch']; m=ns['HybridKANQuantumModel'](15); x=ns['X_train'][:4]; out=m(x); assert out.shape==(4,1) and torch.isfinite(out).all(); out.mean().backward(); assert all(p.grad is None or torch.isfinite(p.grad).all() for p in m.parameters()); return {'shape':list(out.shape)}
if all(results['import_'+k]['status']=='PASS' for k in ['kan','pennylane']):check('original_hybrid_forward_backward',full)
else:results['original_hybrid_forward_backward']={'status':'BLOCKED','reason':'Missing kan and/or pennylane; no substitute model used'}
versions={}
for p in ['torch','numpy','pandas','scipy','scikit-learn','pykan','PennyLane','PennyLane-Lightning','matplotlib']:
    try:versions[p]=version(p)
    except PackageNotFoundError:versions[p]=None
output={'id':'P0-SMOKE-001','scope':'synthetic component checks, not P1 or model validation','python':sys.version,'platform':platform.platform(),'versions':versions,'results':results,'cuda_available':ns['torch'].cuda.is_available() if 'torch' in ns else None}
(root/'04_initialization/smoke_results.json').write_text(json.dumps(output,indent=2));print(json.dumps(output,indent=2))
