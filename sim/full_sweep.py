#!/usr/bin/env python3
"""Full combinatorial substance sweep: EVERY subset (2^N) of a base set of N agents, a few seeds each, on the ictal scenario.
Reduced to keep it tractable (documented): shorter horizon T_SWEEP and SEEDS_SWEEP seeds, checkpointed to results/full_sweep/.
Parallel across CPU cores. Speculative testbed; no clinical claims; no dosing advice.
Resumable: already-finished subset keys are skipped."""
import os, sys, json, time, itertools, csv
import numpy as np
from multiprocessing import Pool, cpu_count
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"model"))
OUT=os.path.join(ROOT,"results","full_sweep"); os.makedirs(OUT,exist_ok=True)
PART=os.path.join(OUT,"partials"); os.makedirs(PART,exist_ok=True)
# base set of 10 agents -> 2^10 = 1024 subsets (incl. the empty set = NONE base case)
BASE=["THC","CBD","PSILOCYBIN","IBUPROFEN","SSRI","CARBAMAZEPINE","LAMOTRIGINE","VALPROATE","LEVETIRACETAM","BENZO"]
SEEDS_SWEEP=[0,1]            # reduction: 2 seeds (v1 uses 3)
T_SWEEP=24.0                 # reduction: 24 s horizon (v1 uses 40 s) -- documented in README
def subset_key(ss): return "NONE" if not ss else "+".join(ss)
def worker(args):
    import engine, metrics as MM
    ss,=args
    subs=tuple(ss) if ss else ("NONE",)
    pf=os.path.join(PART,subset_key(ss)+".json")
    if os.path.exists(pf):
        try: return json.load(open(pf))
        except Exception: pass
    rows=[]
    for sd in SEEDS_SWEEP:
        tk=engine.run(seed=sd,scenario="ictal",drives=None,subs=subs,T=T_SWEEP); rows.append(MM.metrics(tk))
    agg={}
    for k in MM.METRIC_KEYS+["R_global_median","locked_max","n_pip_events","recon_bad"]:
        agg[k]=float(np.mean([r[k] for r in rows]))
    rec={"key":subset_key(ss),"members":list(ss),"size":len(ss),**agg}
    json.dump(rec,open(pf,"w"))
    return rec
def main():
    t0=time.time()
    allsubs=[]
    for k in range(len(BASE)+1):
        for comb in itertools.combinations(BASE,k): allsubs.append(list(comb))
    print(f"[sweep] {len(allsubs)} subsets of {len(BASE)} agents; seeds={SEEDS_SWEEP}; T={T_SWEEP}s; cores={cpu_count()}",flush=True)
    res={}; done=0
    with Pool(max(1,cpu_count()-1)) as pool:
        for rec in pool.imap_unordered(worker,[(s,) for s in allsubs],chunksize=4):
            res[rec["key"]]=rec; done+=1
            if done%50==0: 
                json.dump(res,open(os.path.join(OUT,"_checkpoint.json"),"w")); 
                print(f"[sweep] {done}/{len(allsubs)} ({time.time()-t0:.0f}s)",flush=True)
    json.dump(res,open(os.path.join(OUT,"sweep_results.json"),"w"),indent=0)
    # CSV
    keys=["key","size"]+MM.METRIC_KEYS+["R_global_median","locked_max","n_pip_events","recon_bad"]
    with open(os.path.join(OUT,"sweep_results.csv"),"w",newline="") as f:
        w=csv.writer(f); w.writerow(keys)
        for r in res.values(): w.writerow([r.get(k) for k in keys])
    print(f"[sweep] DONE {len(res)} subsets in {time.time()-t0:.0f}s -> {OUT}/sweep_results.csv",flush=True)
    import analyze_sweep
    analyze_sweep.main()
if __name__=="__main__":
    import metrics as MM
    main()
