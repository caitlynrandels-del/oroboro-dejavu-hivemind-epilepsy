#!/usr/bin/env python3
"""Metrics extracted from a finished Tank log. Speculative testbed; no clinical claims."""
import numpy as np, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); 
if HERE not in sys.path: sys.path.insert(0,HERE)
import engine
RI=engine.RI; RN=engine.RN
def metrics(tk):
    L=tk.log
    A=np.array(L['Amean']); R=np.array(L['R']); Rr=np.array(L['Rreg']); Ar=np.array(L['Areg'])
    fam=np.array(L['fam']); rec=np.array(L['rec']); ict=np.array(L['ictal']).sum(1)
    br=np.array(L['band_reg'])            # steps x NR x 4
    bands=np.array(L['bands'])            # steps x 4
    cbf=np.array(L['cbf']); pge2=np.array(L['pge2']); sponge=np.array(L['sponge_fill'])
    m=dict(
      ictal_frac=float((ict>0).mean()), ictal_region_steps=int((ict>0).sum()), ictal_max_regions=int(ict.max()),
      n_dejavu_events=len(tk.events['dejavu']), dejavu_steps=int(sum(L['dejavu'])),
      R_global_median=float(np.median(R)), R_global_max=float(R.max()),
      fam_max=float(fam.max()), rec_max=float(rec.max()), mismatch_max=float((fam-rec).max()), mismatch_mean=float((fam-rec).mean()),
      plv_mean=float(np.mean(L['plv_mean'])), locked_max=int(max(L['locked'])), locked_mean=float(np.mean(L['locked'])),
      snapped_max=int(max(L['snapped'])), n_snap_events=len(tk.events['snap']), n_lock_events=len(tk.events['lock']),
      n_pip_events=len(tk.events['pip']), pip_regions=sorted({e['region'] for e in tk.events['pip']}),
      rad_scale_max=float(tk.rad_scale.max()), sponge_fill_max=float(sponge.max()),
      PIVC_A_mean=float(Ar[:,RI['PIVC']].mean()), PIVC_A_max=float(Ar[:,RI['PIVC']].max()),
      TRG_A_mean=float(Ar[:,RI['TRG']].mean()), TRG_A_max=float(Ar[:,RI['TRG']].max()),
      ENT_A_mean=float(Ar[:,RI['ENT']].mean()),
      cbf_ENT_mean=float(cbf[:,RI['ENT']].mean()), cbf_HPC_mean=float(cbf[:,RI['HPC']].mean()),
      pge2_TRG_mean=float(pge2[:,RI['TRG']].mean()), pge2_ENT_mean=float(pge2[:,RI['ENT']].mean()),
      glu_mean=float(np.mean(L['glu'])), gabaA_mean=float(np.mean(L['gabaA'])), ecb_mean=float(np.mean(L['ecb'])),
      recon_bad=int(tk.recon_bad), n_steps=len(R),
    )
    # shading transitions (band changes) and sum-check pass rate
    bt=np.array(L['bands']); m['shade_band_final']=[int(x) for x in bt[-1]]
    m['shade_sumcheck_pass']=int((np.array(L['recon_bad'])==0).all())
    m['shade_overt_steps']=int((bt[:,3]>0).sum())
    return m
METRIC_KEYS=["ictal_frac","n_dejavu_events","mismatch_mean","R_global_median","plv_mean","locked_mean",
             "n_snap_events","n_pip_events","PIVC_A_mean","TRG_A_mean","cbf_ENT_mean","pge2_TRG_mean",
             "glu_mean","gabaA_mean","ecb_mean"]
