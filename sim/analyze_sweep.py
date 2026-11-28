#!/usr/bin/env python3
"""Analyze the full sweep for NON-ADDITIVE interactions: for each subset, compare the observed metric to the ADDITIVE
expectation built from the single-agent deltas vs the NONE base case. Rank top synergistic / antagonistic mixes.
Synergy here is purely a model-internal, speculative construct. No clinical claims."""
import os, sys, json, csv
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
OUT=os.path.join(ROOT,"results","full_sweep")
FOCUS=["ictal_frac","n_dejavu_events","n_pip_events","R_global_median","mismatch_mean","gabaA_mean","glu_mean"]
def main():
    res=json.load(open(os.path.join(OUT,"sweep_results.json")))
    base=res["NONE"]; singles={m:res[m] for m in res if res[m]["size"]==1}
    rows=[]
    for key,r in res.items():
        if r["size"]<2: continue
        rec={"key":key,"size":r["size"]}
        for met in FOCUS:
            add_expect=base[met]+sum((singles[m][met]-base[met]) for m in r["members"])
            obs=r[met]; rec[met+"_obs"]=obs; rec[met+"_add"]=add_expect; rec[met+"_dev"]=obs-add_expect
        rows.append(rec)
    json.dump(rows,open(os.path.join(OUT,"interactions.json"),"w"))
    with open(os.path.join(OUT,"interactions.csv"),"w",newline="") as f:
        cols=["key","size"]+[m+s for m in FOCUS for s in ("_obs","_add","_dev")]
        w=csv.writer(f); w.writerow(cols)
        for r in rows: w.writerow([r.get(c) for c in cols])
    # rankings on ictal_frac deviation (negative dev = more seizure-suppressing than additive = synergy for control)
    rows.sort(key=lambda r:r["ictal_frac_dev"])
    top={"most_synergistic_seizure_suppression":[(r["key"],round(r["ictal_frac_dev"],3),round(r["ictal_frac_obs"],3)) for r in rows[:15]],
         "most_antagonistic_seizure_suppression":[(r["key"],round(r["ictal_frac_dev"],3),round(r["ictal_frac_obs"],3)) for r in rows[-15:]]}
    rows.sort(key=lambda r:r["n_dejavu_events_dev"])
    top["dejavu_most_reduced_vs_additive"]=[(r["key"],round(r["n_dejavu_events_dev"],2)) for r in rows[:10]]
    top["dejavu_most_increased_vs_additive"]=[(r["key"],round(r["n_dejavu_events_dev"],2)) for r in rows[-10:]]
    json.dump(top,open(os.path.join(OUT,"interaction_rankings.json"),"w"),indent=1)
    print("interactions analyzed:",len(rows),"subsets size>=2")
    print("top synergistic (seizure suppression beyond additive):")
    for k,d,o in top["most_synergistic_seizure_suppression"][:8]: print(f"   {k:45s} dev={d:+.3f} obs_ictal_frac={o:.3f}")
    print("top antagonistic:")
    for k,d,o in top["most_antagonistic_seizure_suppression"][-8:]: print(f"   {k:45s} dev={d:+.3f} obs_ictal_frac={o:.3f}")
if __name__=="__main__": main()
