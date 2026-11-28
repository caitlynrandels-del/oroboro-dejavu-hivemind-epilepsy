#!/usr/bin/env python3
"""v1 runner: fixed scenarios + a curated substance panel (base, singles, cannabis profiles, key pairs, key triples) on the
ictal scenario. Writes results/v1/*.json and results/v1/metrics_table.csv. Fixed seeds. Speculative testbed; no clinical claims."""
import os, sys, json, csv, time
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"model"))
import engine, metrics as MM
OUT=os.path.join(ROOT,"results","v1"); os.makedirs(OUT,exist_ok=True)
SEEDS=[0,1,2]; T=40.0
SCENARIOS=[  # (label, scenario, drives, subs)
 ("S1_baseline","baseline",None,("NONE",)),
 ("S2_interictal","interictal",None,("NONE",)),
 ("S3_ictal","ictal",None,("NONE",)),
 ("S4_ictal_vestibular","ictal_vestibular",{"VEST":(8,38,1.2)},("NONE",)),
 ("S5_ictal_tooth","ictal_tooth",{"TOOTH":(8,38,1.2)},("NONE",)),
 ("S6_anticonvulsant_GABA","ictal",None,("BENZO",)),
 ("S7_baseline_vestibular","baseline",{"VEST":(8,38,1.2)},("NONE",)),
 ("S8_baseline_tooth_sinus","baseline",{"TOOTH":(8,38,1.2),"SINUS":(20,38,1.0)},("NONE",)),
]
# substance panel, all run on the ICTAL scenario (the informative one)
SINGLES=["NONE","THC","CBD","CANNABIS_THC_DOM","CANNABIS_BALANCED","CANNABIS_CBD_DOM","PSILOCYBIN",
         "IBUPROFEN","NAPROXEN","SSRI","CARBAMAZEPINE","LAMOTRIGINE","VALPROATE","LEVETIRACETAM","BENZO"]
PAIRS=[("CBD","BENZO"),("SSRI","PSILOCYBIN"),("THC","PSILOCYBIN"),("IBUPROFEN","VALPROATE"),
       ("CARBAMAZEPINE","LAMOTRIGINE"),("VALPROATE","LAMOTRIGINE"),("CBD","VALPROATE"),("THC","BENZO"),
       ("PSILOCYBIN","BENZO"),("SSRI","CARBAMAZEPINE")]
TRIPLES=[("VALPROATE","LAMOTRIGINE","BENZO"),("CBD","BENZO","VALPROATE"),("THC","CBD","PSILOCYBIN"),
         ("SSRI","PSILOCYBIN","BENZO")]
def run_cond(scenario,drives,subs):
    rows=[]
    for sd in SEEDS:
        tk=engine.run(seed=sd,scenario=scenario,drives=drives,subs=subs,T=T)
        rows.append(MM.metrics(tk))
    agg={}
    for k in rows[0]:
        vals=[r[k] for r in rows]
        if isinstance(vals[0],(int,float)): agg[k]=float(np.mean(vals)); agg[k+"_sd"]=float(np.std(vals))
        else: agg[k]=vals[0]
    return agg,rows
def main():
    t0=time.time(); scen_res={}; 
    for label,sc,dr,sub in SCENARIOS:
        agg,rows=run_cond(sc,dr,sub); agg["label"]=label; agg["scenario"]=sc; agg["subs"]=list(sub); agg["drives"]=dr
        scen_res[label]=agg; print(f"[scenario] {label}: ictal_frac={agg['ictal_frac']:.2f} dejavu={agg['n_dejavu_events']:.1f} pip={agg['n_pip_events']:.1f} reconbad={agg['recon_bad']:.0f}",flush=True)
    json.dump(scen_res,open(os.path.join(OUT,"scenarios.json"),"w"),indent=1)
    sub_res={}
    conds=[("single",[s]) for s in SINGLES]+[("pair",list(p)) for p in PAIRS]+[("triple",list(t)) for t in TRIPLES]
    for kind,subs in conds:
        key=("NONE" if subs==["NONE"] else "+".join(subs))
        agg,rows=run_cond("ictal",None,subs); agg["kind"]=kind; agg["subs"]=subs; agg["key"]=key
        sub_res[key]=agg; print(f"[subs/{kind}] {key}: ictal_frac={agg['ictal_frac']:.2f} dejavu={agg['n_dejavu_events']:.1f} pip={agg['n_pip_events']:.1f} snap={agg['n_snap_events']:.1f} gabaA={agg['gabaA_mean']:.2f}",flush=True)
    json.dump(sub_res,open(os.path.join(OUT,"substances_ictal.json"),"w"),indent=1)
    # metrics table CSV
    with open(os.path.join(OUT,"metrics_table.csv"),"w",newline="") as f:
        cols=["group","label"]+MM.METRIC_KEYS+["R_global_max","locked_max","snapped_max","rad_scale_max","recon_bad"]
        w=csv.writer(f); w.writerow(cols)
        for label,a in scen_res.items():
            w.writerow(["scenario",label]+[round(a[k],4) for k in MM.METRIC_KEYS]+[round(a["R_global_max"],3),a["locked_max"],a["snapped_max"],round(a["rad_scale_max"],3),a["recon_bad"]])
        for key,a in sub_res.items():
            w.writerow(["ictal+"+a["kind"],key]+[round(a[k],4) for k in MM.METRIC_KEYS]+[round(a["R_global_max"],3),a["locked_max"],a["snapped_max"],round(a["rad_scale_max"],3),a["recon_bad"]])
    tot_recon=sum(a["recon_bad"] for a in list(scen_res.values())+list(sub_res.values()))
    print(f"DONE v1 in {time.time()-t0:.1f}s; conditions={len(scen_res)+len(sub_res)}; total recon_bad={tot_recon}")
if __name__=="__main__": main()
