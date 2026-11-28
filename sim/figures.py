#!/usr/bin/env python3
"""Figures (PNG) for the Oroboro deja-vu/hive/epilepsy/ENT testbed. Speculative; no clinical claims."""
import os, sys, json
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"model"))
import engine, metrics as MM
FIG=os.path.join(ROOT,"figures"); os.makedirs(FIG,exist_ok=True)
RN=engine.RN; RI=engine.RI
NOTE="Speculative architecture testbed - no clinical claims"
def save(fig,name): fig.text(0.5,0.005,NOTE,ha="center",fontsize=7,color="#888"); fig.savefig(os.path.join(FIG,name),dpi=120,bbox_inches="tight"); plt.close(fig); print("fig",name)

def fig_scenarios():
    scs=[("baseline","baseline",None,("NONE",)),("interictal","interictal",None,("NONE",)),
         ("ictal","ictal",None,("NONE",)),("ictal+GABA(anticonv.)","ictal",None,("BENZO",))]
    fig,ax=plt.subplots(4,2,figsize=(12,11))
    for i,(lab,sc,dr,sub) in enumerate(scs):
        tk=engine.run(seed=0,scenario=sc,drives=dr,subs=sub,T=40.0); L=tk.log
        t=np.array(L['t']); Ar=np.array(L['Areg']); fam=np.array(L['fam']); rec=np.array(L['rec']); R=np.array(L['R'])
        a=ax[i,0]
        for r in ["ERC","HPC","NEO","PIVC"]: a.plot(t,Ar[:,RI[r]],label=r,lw=1)
        a.plot(t,R,'k--',lw=0.8,label="hive R")
        a.set_ylim(0,1.05); a.set_ylabel("activity / R"); a.set_title(f"{lab}: regional activity + hive order",fontsize=10)
        if i==0: a.legend(fontsize=7,ncol=5,loc="upper right")
        b=ax[i,1]
        b.plot(t,fam,label="familiarity (rhinal)",color="#d9534f"); b.plot(t,rec,label="recollection (HPC+coupling)",color="#337ab7")
        dv=np.array(L['dejavu']); b.fill_between(t,0,1,where=dv>0,color="#f0ad4e",alpha=0.3,label="deja-vu window")
        b.set_ylim(0,1.05); b.set_title(f"{lab}: familiarity vs recollection",fontsize=10)
        if i==0: b.legend(fontsize=7,loc="upper right")
    ax[-1,0].set_xlabel("time (s)"); ax[-1,1].set_xlabel("time (s)")
    fig.suptitle("Scenario dynamics: baseline / interictal / ictal / anticonvulsant-like GABA boost",fontsize=12)
    save(fig,"fig1_scenarios.png")

def fig_pip_strings():
    tk=engine.run(seed=0,scenario="ictal",T=40.0); L=tk.log; t=np.array(L['t'])
    fig,ax=plt.subplots(2,2,figsize=(12,8))
    sp=np.array(L['sponge_fill'])
    for r in ["ERC","HPC","NEO"]: ax[0,0].plot(t,sp[:,RI[r]],label=r,lw=1)
    ax[0,0].axhline(0.95,color="r",ls=":",lw=0.8,label="PIP trigger 0.95"); ax[0,0].set_title("Sponge fill fraction (PIP absorption)",fontsize=10); ax[0,0].legend(fontsize=7); ax[0,0].set_ylabel("fill")
    pe=tk.events['pip']
    if pe:
        import collections; c=collections.Counter(e['region'] for e in pe)
        ax[0,1].bar(list(c),list(c.values()),color="#5cb85c"); ax[0,1].set_title(f"PIP boundary-growth events ({len(pe)} total)",fontsize=10); ax[0,1].set_ylabel("events")
    ax[1,0].plot(t,L['locked'],label="locked strings",color="#337ab7"); ax[1,0].plot(t,L['snapped'],label="snapped strings",color="#d9534f")
    ax[1,0].set_title("String lock / snap over time",fontsize=10); ax[1,0].legend(fontsize=7); ax[1,0].set_xlabel("time (s)"); ax[1,0].set_ylabel("count")
    bands=np.array(L['bands']); lab=["dark","quiet","active","overt"]; col=["#222","#6c757d","#5bc0de","#f0ad4e"]
    for j in range(4): ax[1,1].plot(t,bands[:,j],label=lab[j],color=col[j],lw=1)
    ax[1,1].set_title("Cell-shading band counts (sum = N every step)",fontsize=10); ax[1,1].legend(fontsize=7); ax[1,1].set_xlabel("time (s)"); ax[1,1].set_ylabel("agents")
    fig.suptitle("Ictal scenario: sponge/PIP growth, string lock/snap, shading bands",fontsize=12)
    save(fig,"fig2_pip_strings_shading.png")

def fig_peripheral():
    base=engine.run(seed=0,scenario="baseline",T=40.0)
    vest=engine.run(seed=0,scenario="baseline",drives={"VEST":(8,30,1.2)},T=40.0)
    tooth=engine.run(seed=0,scenario="baseline",drives={"TOOTH":(8,30,1.2),"SINUS":(15,30,1.0)},T=40.0)
    fig,ax=plt.subplots(1,2,figsize=(12,4.5))
    for tk,lab,c in [(base,"rest","#888"),(vest,"vestibular drive","#5bc0de")]:
        t=np.array(tk.log['t']); Ar=np.array(tk.log['Areg']); ax[0].plot(t,Ar[:,RI['PIVC']],label=f"PIVC ({lab})",color=c)
    ax[0].axvspan(8,30,color="#5bc0de",alpha=0.12); ax[0].set_title("Vertigo layer: vestibular drive -> PIVC activity",fontsize=10); ax[0].legend(fontsize=8); ax[0].set_xlabel("time (s)"); ax[0].set_ylabel("PIVC activity")
    for tk,lab,c in [(base,"rest","#888"),(tooth,"tooth+sinus drive","#d9534f")]:
        t=np.array(tk.log['t']); Ar=np.array(tk.log['Areg']); pg=np.array(tk.log['pge2'])
        ax[1].plot(t,Ar[:,RI['TRG']],label=f"TRG ({lab})",color=c)
    ax[1].axvspan(8,30,color="#d9534f",alpha=0.12); ax[1].set_title("Tooth layer: nociception -> trigeminal (TRG) activity",fontsize=10); ax[1].legend(fontsize=8); ax[1].set_xlabel("time (s)"); ax[1].set_ylabel("TRG activity")
    fig.suptitle("Peripheral coupling layers (vestibular / tooth-sinus) - speculative",fontsize=12)
    save(fig,"fig3_peripheral.png")

def fig_substance_heatmap():
    j=json.load(open(os.path.join(ROOT,"results","v1","substances_ictal.json")))
    keys=list(j); mets=["ictal_frac","n_dejavu_events","n_pip_events","R_global_median","mismatch_mean","gabaA_mean","glu_mean","ecb_mean","PIVC_A_mean","TRG_A_mean"]
    M=np.array([[j[k][m] for m in mets] for k in keys],float)
    # normalize each column to NONE baseline ratio where sensible
    base=M[keys.index("NONE")]
    Z=(M-M.mean(0))/ (M.std(0)+1e-9)
    fig,ax=plt.subplots(figsize=(11,0.33*len(keys)+2))
    im=ax.imshow(Z,aspect="auto",cmap="RdBu_r",vmin=-2,vmax=2)
    ax.set_xticks(range(len(mets))); ax.set_xticklabels(mets,rotation=40,ha="right",fontsize=8)
    ax.set_yticks(range(len(keys))); ax.set_yticklabels(keys,fontsize=7)
    fig.colorbar(im,ax=ax,label="z-score across conditions"); ax.set_title("Substance panel on ictal scenario (z-scored metrics)",fontsize=11)
    save(fig,"fig4_substance_heatmap.png")

def fig_chbmit():
    g=json.load(open(os.path.join(ROOT,"results","data_grounding","chbmit_grounding.json")))
    sy=g["chb01_sync"]; wins=[w for w in sy if w not in ("channels","fs_hz")]
    fig,ax=plt.subplots(1,2,figsize=(12,4.5))
    import re
    short=[w.split("_chb")[0] for w in wins]
    for bn,c in [("theta_4_8","#337ab7"),("beta_13_30","#5cb85c"),("gamma_30_45","#d9534f")]:
        ax[0].plot(short,[sy[w][bn]["R"] for w in wins],'o-',label=bn,color=c)
        ax[1].plot(short,[sy[w][bn]["PLV"] for w in wins],'o-',label=bn,color=c)
    ax[0].set_title("CHB-MIT chb01: Kuramoto R by state",fontsize=10); ax[0].set_ylabel("order parameter R"); ax[0].legend(fontsize=7); ax[0].tick_params(axis='x',rotation=20)
    ax[1].set_title("CHB-MIT chb01: mean pairwise PLV by state",fontsize=10); ax[1].set_ylabel("PLV"); ax[1].legend(fontsize=7); ax[1].tick_params(axis='x',rotation=20)
    sm=g["summary"]
    fig.suptitle(f"Open CHB-MIT grounding (18 bipolar channels) - {sm['n_seizures_parsed']} seizures parsed, median {sm['dur_median_s']:.0f}s",fontsize=11)
    save(fig,"fig5_chbmit_grounding.png")

if __name__=="__main__":
    fig_scenarios(); fig_pip_strings(); fig_peripheral(); fig_chbmit()
    if os.path.exists(os.path.join(ROOT,"results","v1","substances_ictal.json")): fig_substance_heatmap()
    print("figures done")
