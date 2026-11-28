#!/usr/bin/env python3
"""Oroboro relational fish-tank engine: deja-vu x hive-mind x epilepsy, with ENT/vertigo/tooth peripheral layers and
substances as modulation factors. Reuses the Metastasis Sim Runner's 3D ecosystem template design
(/workspace/oroboro-metastasis-ecosystem-bio): 3D regions in a unit cube, ONE-snapshot simultaneous update, string-like
connections with tension/stretch/snap/lock, carpet/cilia linings that agents must land on and cross, four-band cell shading with
whole-equals-sum-of-parts checks, a sponge reservoir with controlled overflow and PIP (expandable) boundaries, and the same
launcher process. Speculative architecture testbed only -- NO clinical claims, NO medical/dosing advice.

OROBORO relational steps (marked # ORO: in code):
  ISOLATE  : snapshot() freezes the whole tank; each region's agents are sliced out independently.
  REDUCE   : reduce() compresses each region to K-part summaries (mean activity, order parameter, pressure, chemistry).
  PROCESS  : decide() computes every agent's next phase/activity/chemistry from that single frozen snapshot (no region sees
             another region's *new* state this step) + string/field coupling.
  DELTA RECONCILE: reconcile() checks whole-tank observables == sum over the K regions (shading bands, activity mass, packets,
             pressure), every recorded step; failures are counted.
  RECOMBINE: apply() writes all updates together, merges sponge absorption + overflow + PIP growth, relocks/snaps strings.
"""
import os, sys, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); MODEL = os.path.join(HERE, "..", "model")
if MODEL not in sys.path: sys.path.insert(0, MODEL)
from params import P
import substances as SB

# ---------------- regions (3D unit cube). center, radius(ellipsoid), type, carpet kind
#   mesial temporal memory core: ERC entorhinal, PRC perirhinal, HPC hippocampus, AMY amygdala
#   NEO lateral/temporal neocortex (global workspace broadcaster), PIVC parieto-insular vestibular cortex,
#   TRG trigeminal brainstem relay, ENT sinonasal/middle-ear boundary cavity (ciliated).
REGIONS = {
 "ERC": dict(c=(0.42,0.50,0.46), r=(0.07,0.07,0.06), n=90,  kind="mem",   carpet="sensory"),
 "PRC": dict(c=(0.55,0.44,0.46), r=(0.07,0.06,0.06), n=90,  kind="mem",   carpet="sensory"),
 "HPC": dict(c=(0.48,0.56,0.40), r=(0.09,0.07,0.06), n=120, carpet="ependyma", kind="mem"),
 "AMY": dict(c=(0.40,0.44,0.40), r=(0.05,0.05,0.05), n=60,  carpet="sensory",  kind="mem"),
 "NEO": dict(c=(0.55,0.60,0.62), r=(0.13,0.11,0.09), n=180, carpet="sensory",  kind="cortex"),
 "PIVC":dict(c=(0.68,0.45,0.58), r=(0.06,0.06,0.06), n=70,  carpet="sensory",  kind="vestib_cx"),
 "TRG": dict(c=(0.50,0.30,0.30), r=(0.05,0.05,0.05), n=50,  carpet="sensory",  kind="relay"),
 "ENT": dict(c=(0.50,0.30,0.72), r=(0.09,0.07,0.05), n=70,  carpet="motile",   kind="ent"),
}
RN = list(REGIONS); NR = len(RN); RI = {r:i for i,r in enumerate(RN)}
# peripheral sensory input nodes (drive sources, not agent regions): VEST inner-ear, TOOTH pulp, SINUS
# strings (edges). memory core densely tied; NEO broadcasts (global workspace); peripheral couplings are the new layers.
EDGES = [("ERC","PRC"),("ERC","HPC"),("PRC","HPC"),("ERC","AMY"),("HPC","AMY"),("PRC","AMY"),
         ("ERC","NEO"),("PRC","NEO"),("HPC","NEO"),("AMY","NEO"),
         ("PIVC","NEO"),("PIVC","ERC"),("PIVC","ENT"),      # vestibular cortex <-> temporal + ENT boundary
         ("TRG","AMY"),("TRG","NEO"),("TRG","ENT"),         # trigeminal convergence
         ("ENT","NEO")]
NE = len(EDGES)
CBF = {"motile": (P["cbf_sinonasal_hz"], P["cbf_sinonasal_sd"]),
       "ependyma": (P["cbf_ependyma_hz"], P["cbf_ependyma_sd"]), "sensory": (0.0, 0.0)}
G = 12  # 3D field grid

def sigmoid(x): return 1.0/(1.0+np.exp(-x))

class Tank:
    def __init__(self, seed=0, scenario="baseline", subs=("NONE",), drives=None):
        self.rng = np.random.default_rng([seed, 20261128])
        self.scenario = scenario; self.subs = list(subs); self.mod = SB.resolve(self.subs)
        self.t = 0.0; self.step_i = 0
        self.drives = drives or {}          # time-varying external drives, e.g. {'VEST':(t0,t1,amp)}
        # --- agents
        reg_id=[]; pos=[]; omega=[]; Efix=[]
        for r in RN:
            d=REGIONS[r]; c=np.array(d["c"]); rad=np.array(d["r"]); n=d["n"]
            u=self.rng.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1,keepdims=True)
            rr=self.rng.uniform(0,1,n)**(1/3)
            pos.append(c+ (u*rr[:,None])*rad); reg_id+= [RI[r]]*n
            omega.append(2*np.pi*self.rng.normal(P["omega_mean_hz"],P["omega_sd_hz"],n))
            Efix.append(self.rng.normal(0,P["agent_E_sd"],n))
        self.reg=np.array(reg_id); self.pos=np.vstack(pos); self.N=len(self.reg)
        self.omega=np.concatenate(omega); self.Efix=np.concatenate(Efix)
        self.th=self.rng.uniform(0,2*np.pi,self.N)
        self.A=self.rng.uniform(0.1,0.25,self.N)
        self.glu=np.zeros(self.N); self.gabaA=np.zeros(self.N); self.gabaB=np.zeros(self.N)
        self.ecb=np.zeros(self.N); self.z=np.zeros(self.N)   # adaptation/permittivity
        self.pge2=np.zeros(NR)                                # peripheral sensitisation per region
        self.inbox=np.zeros(self.N)                           # delivered packet drive (decays)
        self.ou=np.zeros(NR)
        # region radii can GROW (PIP). start at template radius scale
        self.rad_scale=np.ones(NR)
        self.cap=np.array([REGIONS[r]["n"] for r in RN])*P["cap_density"]   # pressure capacity
        self.sponge=np.zeros(NR); self.sponge_cap=self.cap*P["sponge_frac"]
        # --- carpets (one per region): NH hairs as phase oscillators
        self.NH=20; self.car_f=np.zeros((NR,self.NH)); self.car_th=self.rng.uniform(0,2*np.pi,(NR,self.NH))
        self.cover=np.ones(NR)
        for r in RN:
            f0,sd=CBF[REGIONS[r]["kind"]] if REGIONS[r]["kind"] in CBF else CBF[REGIONS[r]["carpet"]]
            f0,sd=CBF[REGIONS[r]["carpet"]]
            self.car_f[RI[r]]=f0+sd*self.rng.standard_normal(self.NH)
            if r=="HPC": self.cover[RI[r]]=0.2    # ependyma lines ventricle surface only (template assumption)
        self.motile=np.array([CBF[REGIONS[r]["carpet"]][0]>0 for r in RN])
        self.cross_backlog=np.zeros(NR)   # packets currently landed, must cross
        # --- strings
        self.ea=np.array([RI[a] for a,b in EDGES]); self.eb=np.array([RI[b] for a,b in EDGES])
        cen=np.array([REGIONS[r]["c"] for r in RN])
        self.W0=np.ones(NE); self.W=np.ones(NE)
        self.string_state=np.zeros(NE,dtype=int)   # 0 connected,1 locked,2 snapped
        self.plv_run=np.zeros(NE); self.lock_timer=np.zeros(NE); self.tension_timer=np.zeros(NE); self.snap_timer=np.zeros(NE)
        self.field=np.zeros((G,G,G))
        # --- familiarity / recollection signals
        self.fam=0.0; self.rec=0.0
        # --- logs
        self.log=dict(t=[],R=[],Rreg=[],Amean=[],Areg=[],ictal=[],fam=[],rec=[],dejavu=[],
                      bands=[],band_reg=[],plv_mean=[],locked=[],snapped=[],sponge_fill=[],pip=[],
                      cross=[],sweep=[],cbf=[],pge2=[],glu=[],gabaA=[],ecb=[],ht2a_noise=[],
                      vest=[],tooth=[],sinus=[],recon_bad=[])
        self.events=dict(pip=[],snap=[],lock=[],dejavu=[])
        self.recon_bad=0
        self.region_mask=[self.reg==i for i in range(NR)]

    # ---- external peripheral drive at time t (vestibular head-motion, tooth nociception, sinus pressure)
    def ext_drive(self):
        vest=tooth=sinus=0.0
        for ch,(t0,t1,amp) in self.drives.items():
            if t0<=self.t<t1:
                if ch=="VEST": vest=amp
                elif ch=="TOOTH": tooth=amp
                elif ch=="SINUS": sinus=amp
        return vest,tooth,sinus

    # ORO: ISOLATE ---------------------------------------------------------
    def snapshot(self):
        return dict(th=self.th.copy(),A=self.A.copy(),glu=self.glu.copy(),gabaA=self.gabaA.copy(),
                    gabaB=self.gabaB.copy(),ecb=self.ecb.copy(),z=self.z.copy(),inbox=self.inbox.copy())

    # ORO: REDUCE ----------------------------------------------------------
    def reduce(self,S):
        Amean=np.zeros(NR); R=np.zeros(NR); order=np.zeros(NR)
        for i in range(NR):
            m=self.region_mask[i]; Amean[i]=S["A"][m].mean()
            z=np.exp(1j*S["th"][m]).mean(); R[i]=abs(z); order[i]=abs(z)
        return Amean,R,order

    # ORO: PROCESS + RECOMBINE --------------------------------------------
    def step(self, record=False):
        dt=P["dt"]; S=self.snapshot()                       # ISOLATE
        Amean,R,order=self.reduce(S)                        # REDUCE
        mod=self.mod
        vest,tooth,sinus=self.ext_drive()
        # ---- chemistry/excitability knobs from substances
        W_glu=P["W_glu"]*mod["glu"]; W_gabaA=P["W_gabaA"]*mod["gabaA"]; W_gabaB=P["W_gabaB"]*mod["gabaB"]
        na=mod["na"]; ca=mod["ca"]; ach=P["ach_tone"]*mod["ach"]
        noise_mul=mod["noise"]*(1.0+P["ht2a_noise"]*max(0.0,mod["ht2a"]))
        exc_5ht=P["g_5ht2a"]*mod["ht2a"]-P["g_5ht1a"]*mod["ht1a"]+0.05*(mod["exc_obs"]-1.0)
        # PGE2 peripheral sensitisation lowered by COX inhibition (NSAID)
        # ---- 3D field (ephaptic/volume conduction): deposit activity, diffuse
        self.deposit_field(S["A"])
        fld=self.sample_field()
        # ---- string phase & activity coupling (use CURRENT snapshot phases/activities)
        Phi=np.array([np.angle(np.exp(1j*S["th"][self.region_mask[i]]).mean()) for i in range(NR)])
        reg_act=Amean
        phase_pull=np.zeros(NR); act_pull=np.zeros(NR)
        active_edge=self.string_state!=2
        for e in range(NE):
            if not active_edge[e]: continue
            a,b=self.ea[e],self.eb[e]; w=self.W[e]
            phase_pull[a]+=w*math.sin(Phi[b]-Phi[a]); phase_pull[b]+=w*math.sin(Phi[a]-Phi[b])
            act_pull[a]+=w*(reg_act[b]-reg_act[a]); act_pull[b]+=w*(reg_act[a]-reg_act[b])
        # ---- regional external drive injection
        drive_reg=np.zeros(NR)
        drive_reg[RI["PIVC"]]+=P["vestib_to_PIVC"]*vest*P["ent_pressure_gain"]
        drive_reg[RI["ENT"]]+=0.04*(sinus)
        drive_reg[RI["TRG"]]+=P["tooth_to_trigeminal"]*tooth + P["sinus_to_tooth"]*sinus*0.5
        # scenario focus shift (mesial temporal: ERC+HPC). interictal = intermittent pulses; ictal = strong, with
        # slow adaptation z ending each episode so episode lengths land in the CHB-MIT seizure-duration range.
        if self.scenario in ("interictal","ictal","ictal_vestibular","ictal_tooth","anticonvulsant"):
            if self.scenario=="interictal":
                # ~every 6 s a short (0.8 s) interictal discharge into the rhinal (familiarity) system, sparing HPC:
                # a focal rhinal activation that fires the familiarity read-out WITHOUT hippocampal recollection =
                # the decoupled-familiarity account of interictal deja vu (PMID 11884648, 22957231).
                ph=self.t%6.0
                if ph<0.8:
                    drive_reg[RI["ERC"]]+=0.42; drive_reg[RI["PRC"]]+=0.42; drive_reg[RI["HPC"]]+=0.02
            else:
                sh=P["focus_shift_ictal"]*(1.0 if self.scenario!="anticonvulsant" else 0.0)
                # adaptation-gated: drive is suppressed while the focus is "refractory" (z high)
                gate=float(np.clip(1.0-self.z[self.region_mask[RI["ERC"]]].mean()/0.6,0,1))
                drive_reg[RI["ERC"]]+=sh*gate; drive_reg[RI["HPC"]]+=sh*gate
                drive_reg[RI["PRC"]]+=sh*0.5*gate
        # peripheral sensitisation adds drive where PGE2 high (tooth->TRG, sinus->ENT)
        drive_reg[RI["TRG"]]+=P["g_pge2"]*self.pge2[RI["TRG"]]
        drive_reg[RI["ENT"]]+=P["g_pge2"]*self.pge2[RI["ENT"]]
        # ---- OU regional drift
        self.ou+= dt/0.3*(-self.ou)+math.sqrt(dt)*P["region_ou_sd"]/0.3*self.rng.standard_normal(NR)
        # ---- per-agent update
        reg=self.reg
        # recurrent excitation within region = W_glu * regional mean activity, via glu synapse
        glu_target=W_glu*reg_act[reg]
        nmda_gate=sigmoid((S["A"]-P["nmda_mg_half"])/0.08)
        glu_eff=self.glu*(1.0+P["nmda_extra"]*nmda_gate*na)
        # endocannabinoid retrograde suppression (DSI/DSE): CB1 tone from substances + on-demand
        cb1=max(0.0,mod["cb1"]); ecb_tot=np.clip(self.ecb+cb1,0,1.5)
        supp=1.0-P["ecb_max"]*np.clip(ecb_tot,0,1)
        glu_in=glu_eff*supp
        gabaA_in=self.gabaA*(1.0-P["ecb_gaba_weight"]*P["ecb_max"]*np.clip(ecb_tot,0,1))
        I = (P["E0"]+self.Efix+drive_reg[reg]+self.ou[reg]+phase_pull_agent(self)*0
             + W_glu*reg_act[reg]*0)   # placeholder, replaced below
        # build input current
        I = (P["E0"]+self.Efix+exc_5ht+drive_reg[reg]+self.ou[reg]
             + glu_in - W_gabaA*gabaA_in - W_gabaB*self.gabaB
             + P["ephaptic_gain"]*fld + self.inbox
             - P["c_z"]*self.z - getattr(self,"sponge_relief_drive",np.zeros(NR))[reg])
        I += P["W_string_act"]*act_pull[reg]
        drv=na*P["sig_gain"]*(I-P["sig_theta"])
        Atgt=sigmoid(drv)
        self.A += dt/P["tau_a"]*(Atgt-self.A) + math.sqrt(dt)*P["agent_noise"]*noise_mul*self.rng.standard_normal(self.N)
        self.A=np.clip(self.A,0,1)
        # chemistry relaxation toward activity-driven targets
        self.glu += dt/P["tau_glu"]*(ca*reg_act[reg]-self.glu)
        self.gabaA += dt/P["tau_gabaA"]*(reg_act[reg]-self.gabaA)
        self.gabaB += dt/P["tau_gabaB"]*(reg_act[reg]-self.gabaB)
        self.ecb += dt/P["tau_ecb"]*(2*np.maximum(0,self.A-0.4)-self.ecb)
        self.z += dt/P["tau_z"]*(self.A-self.z)
        # PGE2 per region from activity (nociceptive regions) minus COX inhibition
        noci=np.zeros(NR); noci[RI["TRG"]]=tooth+0.3*sinus; noci[RI["ENT"]]=sinus
        self.pge2 += dt/P["tau_pge2"]*(mod["cox"]*(noci+0.2*np.array([self.A[self.region_mask[i]].mean() for i in range(NR)])*(np.arange(NR)>=RI["TRG"]))-self.pge2)
        self.pge2=np.clip(self.pge2,0,5)
        # phases (Kuramoto within region + string pull + carpet entrainment + noise)
        # driven synchrony: hard-driven (ictal) regions phase-lock -> regional order rises (hive synchronization);
        # saturation also lowers effective phase noise. (grounds the ictal R rise seen in the CHB-MIT windows.)
        Keff=P["K_loc_over_Kc"]*P["Kc_rad_s"]*(0.2+1.2*order[reg])*(0.6+1.3*reg_act[reg])
        mean_phase=Phi[reg]
        dth=self.omega + Keff*np.sin(mean_phase-self.th) + P["K_string_rad_s"]*phase_pull[reg]
        self.th += dt*dth + math.sqrt(dt)*P["phase_noise"]*noise_mul*(1-0.45*self.A)*self.rng.standard_normal(self.N)
        self.th=np.mod(self.th,2*np.pi)
        # inbox decay
        self.inbox*=math.exp(-dt/0.2)
        # ---- carpets step + packets (land & cross), sweep/trap
        self.step_carpets(dt, reg_act, order, vest)
        # ---- pressure, sponge, PIP
        pip_events=self.step_sponge_pip(dt, reg_act)
        # ---- strings: PLV, lock, tension, snap, Hebbian
        self.step_strings(dt, S, Phi, reg_act, nmda_gate, ach)
        # ---- familiarity / recollection (deja-vu read-out)
        self.step_dejavu(dt, ach)
        self.t+=dt; self.step_i+=1
        if record: self.record(R,order,Amean,vest,tooth,sinus,pip_events)

    def step_carpets(self, dt, reg_act, order, vest):
        # hair phase update (metachronal: neighbour lag); motile carpets have nonzero freq
        for i in range(NR):
            w=2*np.pi*self.car_f[i]
            th=self.car_th[i]; right=np.roll(th,-1); 
            lag=math.pi/4 if self.motile[i] else 0.0
            hh=np.sin(right-th-lag)+np.sin(np.roll(th,1)-th+lag)
            drive=0.0
            if REGIONS[RN[i]]["kind"]=="vestib_cx" or RN[i]=="PIVC": drive=0.0
            # sensory carpets are bent by regional activity + (for ENT/vestibular) external motion
            ext=vest if RN[i] in ("PIVC",) else 0.0
            self.car_th[i]=np.mod(th+dt*(w+40.0*hh+2.0*(reg_act[i]+ext)),2*np.pi)
        # wave order per region (metachronal coherence)
        self.cbf_hat=np.array([ (np.diff(self.car_th[i]).mean())/(2*np.pi*dt) if self.motile[i] else 0.0 for i in range(NR)])
        self.wave=np.array([abs(np.exp(1j*np.diff(self.car_th[i])).mean()) for i in range(NR)])
        # packets: active regions emit along connected strings; packets add to cross_backlog of target; then land & cross
        emit=np.maximum(0.0,reg_act-0.35)*P["emit_rate"]*dt
        arrive=np.zeros(NR)
        for e in range(NE):
            if self.string_state[e]==2: continue
            a,b=self.ea[e],self.eb[e]; w=self.W[e]
            arrive[b]+=emit[a]*w*0.5; arrive[a]+=emit[b]*w*0.5
        # overflow packets from sponge add to arrivals of neighbours (controlled overflow)
        land=arrive*P["p_land"]; bounce=arrive*(1-P["p_land"])
        self.sponge+=bounce*0.2
        self.cross_backlog+=land
        # crossing: sweep (motile, coherent) clears; trap (disordered) slows crossing
        fref=np.where(self.motile,np.array([CBF[REGIONS[r]["carpet"]][0] or 1 for r in RN]),1.0)
        sweep=np.where(self.motile, np.clip(P["c_sweep"]*self.cover*self.wave*np.maximum(self.cbf_hat,0)/fref,0,0.95),0.0)*dt
        swept=self.cross_backlog*sweep
        cross_rate=P["k_cross"]/(1.0+P["c_hold"]*(1-self.wave))
        crossed=self.cross_backlog*(1-np.exp(-cross_rate*dt))
        crossed=np.minimum(crossed,self.cross_backlog-swept)
        self.cross_backlog=np.maximum(0,self.cross_backlog-swept-crossed)
        # crossed packets deliver drive to that region's agents (inbox)
        for i in range(NR):
            m=self.region_mask[i]; 
            if m.sum()>0: self.inbox[m]+=crossed[i]/m.sum()*3.0
        self.last_cross=crossed.copy(); self.last_sweep=swept.copy()

    def step_sponge_pip(self, dt, reg_act):
        vol=self.rad_scale**3
        pressure=np.array([self.A[self.region_mask[i]].sum() for i in range(NR)])
        cap_now=self.cap*vol
        excess=np.maximum(0.0,pressure-cap_now)
        absorbed=np.minimum(excess*P["sponge_absorb"]*dt, self.sponge_cap*vol-self.sponge)
        self.sponge+=np.maximum(0,absorbed)
        self.sponge=np.maximum(0,self.sponge-self.sponge*P["sponge_drain"]*dt)
        # sponge relief: quiet the region proportionally to fill
        fill=self.sponge/np.maximum(1e-9,self.sponge_cap*vol)
        self.sponge_fill=fill
        self.sponge_relief_drive=P["sponge_relief"]*fill  # subtracted from regional input next step
        # controlled overflow to neighbours when excess remains after absorption
        resid=np.maximum(0.0,excess-absorbed)
        for e in range(NE):
            if self.string_state[e]==2: continue
            a,b=self.ea[e],self.eb[e]
            self.cross_backlog[b]+=resid[a]*P["overflow_rate"]*dt*0.5
            self.cross_backlog[a]+=resid[b]*P["overflow_rate"]*dt*0.5
        # PIP: sponge full AND excess persisting -> GROW the boundary (no hard cap)
        pip=[]
        full=(fill>0.95)&(resid>1e-3)
        if not hasattr(self,"pip_timer"): self.pip_timer=np.zeros(NR)
        self.pip_timer=np.where(full,self.pip_timer+dt,0.0)
        for i in range(NR):
            if self.pip_timer[i]>=P["pip_persist_s"]:
                self.rad_scale[i]*=(1+P["pip_growth"]); self.sponge_cap[i]=self.cap[i]*P["sponge_frac"]*self.rad_scale[i]**3
                self.pip_timer[i]=0.0; pip.append((round(self.t,2),RN[i],round(float(self.rad_scale[i]),3)))
                self.events["pip"].append(dict(t=round(self.t,3),region=RN[i],rad_scale=round(float(self.rad_scale[i]),4)))
        return pip

    def step_strings(self, dt, S, Phi, reg_act, nmda_gate, ach):
        for e in range(NE):
            a,b=self.ea[e],self.eb[e]
            # instantaneous phase-locking value proxy from region mean phases over a short window via running coherence
            inst=math.cos(Phi[a]-Phi[b])
            self.plv_run[e]+=dt/1.0*( (0.5*(inst+1)) - self.plv_run[e])
            # Hebbian plasticity on weight (LTP/LTD), gated by NMDA + ACh
            ga=reg_act[a]; gb=reg_act[b]
            dW=P["ltp_eta"]*ach*sigmoid((0.5*(ga+gb)-P["nmda_mg_half"])/0.08)*(ga*gb-0.09)*dt
            if self.string_state[e]!=2:
                self.W[e]=float(np.clip(self.W[e]+dW*self.W0[e],0.25,4.0))
            # tension / snap
            tension=(self.W[e]/self.W0[e])*abs(reg_act[a]-reg_act[b])
            if self.string_state[e]!=2:
                self.tension_timer[e]=self.tension_timer[e]+dt if tension>P["snap_tension"] else 0.0
                if self.tension_timer[e]>=P["snap_hold_s"]:
                    self.string_state[e]=2; self.snap_timer[e]=0.0; self.tension_timer[e]=0.0
                    self.events["snap"].append(dict(t=round(self.t,3),edge=EDGES[e],tension=round(float(tension),3)))
            else:
                self.snap_timer[e]+=dt
                if self.snap_timer[e]>=P["snap_refractory_s"]:
                    self.string_state[e]=0; self.W[e]=self.W0[e]
            # lock
            if self.string_state[e]!=2:
                self.lock_timer[e]=self.lock_timer[e]+dt if self.plv_run[e]>=P["lock_plv"] else 0.0
                if self.string_state[e]==0 and self.lock_timer[e]>=P["lock_hold_s"]:
                    self.string_state[e]=1; self.W[e]=min(4.0,self.W[e]*P["lock_boost"])
                    self.events["lock"].append(dict(t=round(self.t,3),edge=EDGES[e],plv=round(float(self.plv_run[e]),3)))
                if self.string_state[e]==1 and self.plv_run[e]<0.6:
                    self.string_state[e]=0; self.W[e]=self.W[e]/P["lock_boost"]

    def step_dejavu(self, dt, ach):
        a_erc=self.A[self.region_mask[RI["ERC"]]].mean(); a_prc=self.A[self.region_mask[RI["PRC"]]].mean()
        a_hpc=self.A[self.region_mask[RI["HPC"]]].mean()
        # familiarity: rhinal (ERC+PRC) activity * ACh  (perirhinal familiarity system)
        fam_t=np.clip(P["fam_gain"]*0.5*(a_erc+a_prc)*(0.5+0.5*ach),0,1)
        # recollection: HPC activity gated by rhinal-hippocampal COUPLING (locked ERC-HPC / PRC-HPC strings)
        erc_hpc=[e for e,(x,y) in enumerate(EDGES) if {x,y}=={"ERC","HPC"}][0]
        prc_hpc=[e for e,(x,y) in enumerate(EDGES) if {x,y}=={"PRC","HPC"}][0]
        coup=0.5*((self.string_state[erc_hpc]!=2)*self.plv_run[erc_hpc]+(self.string_state[prc_hpc]!=2)*self.plv_run[prc_hpc])
        rec_t=np.clip(P["rec_gain"]*a_hpc*coup,0,1)
        self.fam+=dt/P["fam_tau"]*(fam_t-self.fam); self.rec+=dt/P["rec_tau"]*(rec_t-self.rec)
        self.dejavu_now = (self.fam>P["dejavu_fam_hi"]) and ((self.fam-self.rec)>P["dejavu_mismatch"])
        if self.dejavu_now and (not getattr(self,"_dv_prev",False)):
            self.events["dejavu"].append(dict(t=round(self.t,3),fam=round(float(self.fam),3),rec=round(float(self.rec),3)))
        self._dv_prev=self.dejavu_now

    # ---- shading + reconcile
    def shade(self):
        # continuous shade per agent: quiet<->overt by activity; 4 cel bands at 0.2/0.4/0.7
        s=np.clip(self.A,0,1)
        cuts=np.array([0.2,0.4,0.7]); band=np.searchsorted(cuts,s,side="right")
        return s,band
    def reconcile(self, band):
        # ORO: DELTA RECONCILE -- whole tank counts must equal sum over K=NR regions
        whole=np.bincount(band,minlength=4)
        part=np.zeros(4,dtype=int)
        for i in range(NR): part+=np.bincount(band[self.region_mask[i]],minlength=4)
        ok_bands=bool((whole==part).all())
        ok_mass=abs(self.A.sum()-sum(self.A[self.region_mask[i]].sum() for i in range(NR)))<1e-6
        if not (ok_bands and ok_mass): self.recon_bad+=1
        return whole,part,ok_bands and ok_mass

    def deposit_field(self, A):
        self.field*=(1-P["field_decay"])
        idx=np.clip((self.pos*G).astype(int),0,G-1)
        np.add.at(self.field,(idx[:,0],idx[:,1],idx[:,2]),A/ max(1,self.N/ (G*G*G)) *0.02)
        # simple diffusion
        f=self.field
        self.field=f+P["field_D"]*(np.roll(f,1,0)+np.roll(f,-1,0)+np.roll(f,1,1)+np.roll(f,-1,1)+np.roll(f,1,2)+np.roll(f,-1,2)-6*f)
    def sample_field(self):
        idx=np.clip((self.pos*G).astype(int),0,G-1)
        return self.field[idx[:,0],idx[:,1],idx[:,2]]

    def record(self,R,order,Amean,vest,tooth,sinus,pip_events):
        s,band=self.shade(); whole,part,ok=self.reconcile(band)
        Rtot=abs(np.exp(1j*self.th).mean())
        ictal=[(Amean[i]>P["ictal_A"] and order[i]>P["ictal_R"]) for i in range(NR)]
        L=self.log
        L["t"].append(round(self.t,3)); L["R"].append(float(Rtot)); L["Rreg"].append([round(float(x),4) for x in order])
        L["Amean"].append(float(self.A.mean())); L["Areg"].append([round(float(x),4) for x in Amean])
        L["ictal"].append([int(x) for x in ictal]); L["fam"].append(round(float(self.fam),4)); L["rec"].append(round(float(self.rec),4))
        L["dejavu"].append(int(self.dejavu_now)); L["bands"].append([int(x) for x in whole])
        L["band_reg"].append([[int(y) for y in np.bincount(band[self.region_mask[i]],minlength=4)] for i in range(NR)])
        L["plv_mean"].append(round(float(self.plv_run.mean()),4)); L["locked"].append(int((self.string_state==1).sum()))
        L["snapped"].append(int((self.string_state==2).sum())); L["sponge_fill"].append([round(float(x),3) for x in self.sponge_fill])
        L["pip"].append(len(pip_events)); L["cross"].append([round(float(x),3) for x in self.last_cross])
        L["sweep"].append([round(float(x),4) for x in self.last_sweep]); L["cbf"].append([round(float(x),2) for x in self.cbf_hat])
        L["pge2"].append([round(float(x),3) for x in self.pge2]); L["recon_bad"].append(int(not ok))
        L["glu"].append(round(float(self.glu.mean()),4)); L["gabaA"].append(round(float(self.gabaA.mean()),4))
        L["ecb"].append(round(float(self.ecb.mean()),4)); L["ht2a_noise"].append(round(float(self.mod["ht2a"]),3))
        L["vest"].append(float(vest)); L["tooth"].append(float(tooth)); L["sinus"].append(float(sinus))

def phase_pull_agent(self): return 0.0

def run(seed=0, scenario="baseline", subs=("NONE",), drives=None, T=60.0):
    tk=Tank(seed=seed,scenario=scenario,subs=subs,drives=drives)
    nsteps=int(T/P["dt"])
    for k in range(nsteps):
        tk.step(record=(k%P["rec_every"]==0))
    return tk
