#!/usr/bin/env python3
"""Substances as testable variables. Each substance is a set of RELATIVE modulation factors on the chemistry/excitability knobs
of the engine. These are dimensionless multipliers/offsets, NOT doses, NOT clinical effects, NOT advice. Direction is anchored to
open-source receptor-target / mechanism statements (Wikipedia, open abstracts, MIT OCW notes); MAGNITUDES ARE ASSUMPTIONS.
Knobs a substance may set (default = no change):
  glu   : x recurrent glutamatergic gain      gabaA : x GABA-A gain          gabaB : x GABA-B gain
  na    : x Na-channel availability (sigmoid slope -> use-dependent excitability; <1 = stabilising)
  ca    : x voltage-gated-Ca / release gain (affects packet emission + glu release)
  ht1a  : + 5-HT1A tone (inhibitory)           ht2a  : + 5-HT2A tone (excitatory + cortical noise)
  cb1   : + CB1 tone (retrograde suppression of release; eCB system)
  cox   : x COX/PGE2 production (<1 = NSAID, lowers peripheral sensitisation)   ach: x acetylcholine tone
  noise : x global phase/activity noise
Every factor below carries a one-line provenance note in SUBSTANCE_NOTES."""
# factor dicts: value is the multiplier (knobs ending default 1.0) or additive tone (ht1a, ht2a, cb1 default 0.0)
SUBS = {
 "NONE":        {},
 "THC":         {"cb1": 0.8, "glu": 0.93, "gabaA": 0.93, "noise": 1.1},
 "CBD":         {"cb1": 0.15, "ca": 0.85, "na": 0.92, "ht1a": 0.3, "glu": 0.95},
 "PSILOCYBIN":  {"ht2a": 1.0, "ht1a": 0.5, "cb1": -0.15, "noise": 1.3},
 "IBUPROFEN":   {"cox": 0.3},
 "NAPROXEN":    {"cox": 0.25},
 "SSRI":        {"ht1a": 0.25, "ht2a": 0.25, "na": 1.0, "exc_obs": 1.1},
 "CARBAMAZEPINE":{"na": 0.6},
 "LAMOTRIGINE": {"na": 0.65, "ca": 0.85, "glu": 0.9},
 "VALPROATE":   {"gabaA": 1.25, "na": 0.85, "glu": 0.92},
 "LEVETIRACETAM":{"ca": 0.8, "sv2a": 0.85},
 "BENZO":       {"gabaA": 1.6},
}
# cannabis combined THC+CBD profiles (ratio of the two single-agent effect vectors)
def blend(a, b, wa, wb):
    out = {}
    for k in set(a) | set(b):
        da = a.get(k, 1.0 if k not in ("ht1a","ht2a","cb1") else 0.0)
        db = b.get(k, 1.0 if k not in ("ht1a","ht2a","cb1") else 0.0)
        out[k] = wa*da + wb*db
    return out
SUBS["CANNABIS_THC_DOM"] = blend(SUBS["THC"], SUBS["CBD"], 0.8, 0.2)
SUBS["CANNABIS_BALANCED"] = blend(SUBS["THC"], SUBS["CBD"], 0.5, 0.5)
SUBS["CANNABIS_CBD_DOM"] = blend(SUBS["THC"], SUBS["CBD"], 0.2, 0.8)

SUBSTANCE_NOTES = {
 "THC": "Partial agonist at CB1 (Ki~40.7 nM) & CB2 (Ki~36 nM) [WIKI_THC]. CB1 is presynaptic, retrograde-suppresses glutamate AND GABA release (DSI/DSE) [WIKI_ECB,WIKI_CB1]; psychoactive, memory-impairing [WIKI_THC]. cb1+, glu/gabaA down, noise up = ASSUME magnitudes.",
 "CBD": "Low affinity at CB1/CB2; antagonist/neg. modulator; GPR55 antagonist; affects neuronal Ca2+ movement in seizure-relevant structures [WIKI_CBD]. RCT-proven anticonvulsant in Dravet (median seizures 12.4->5.9/mo vs placebo) & LGS [PMID28538134,29768152,29395273]. Modeled as mild Na/Ca/glu reduction + 5-HT1A + weak CB1. Magnitudes ASSUME.",
 "PSILOCYBIN": "Pro-drug of psilocin: 5-HT2A/2C/1A agonist; psychedelic effect is 5-HT2A-mediated [WIKI_PSILOCYBIN,WIKI_PSILOCIN]. No trial showed psychedelics induce seizures; trials excluded seizure history [PMC10811552]. Animal psilocin was anticonvulsant (5-HT1A up, CB1 down) [Balabandian 2025, carried PUBLIC_DATA_INPUTS]. ht2a+ht1a+, slight CB1 down, noise up.",
 "IBUPROFEN": "Non-selective COX-1/COX-2 inhibitor -> less PGE2 (pain/fever/inflammation) [WIKI_IBUPROFEN,WIKI_NSAID]. Not shown to change human seizure threshold; animal data mixed [carried PUBLIC_DATA_INPUTS]. Modeled only as cox down (peripheral sensitisation), no central excitability change.",
 "NAPROXEN": "Non-selective NSAID, same COX mechanism as ibuprofen [WIKI_NAPROXEN,WIKI_NSAID]. cox down.",
 "SSRI": "Raises synaptic serotonin -> more 5-HT1A & 5-HT2A tone. Observational seizure OR 1.48 (general pop.), but neutral at therapeutic doses in people with epilepsy [PMID37996536; carried inputs]. Small net excitability bump 'exc_obs' flagged as the observational (confounded) reading.",
 "CARBAMAZEPINE": "Use-dependent Na-channel blocker, partial/GTC seizures [OCW_HST151_ANTICONV,WIKI_CARBAMAZEPINE]. na down.",
 "LAMOTRIGINE": "Voltage-sensitive Na & Ca channel inhibition -> suppresses glutamate/aspartate release [WIKI_LAMOTRIGINE,OCW_HST151_ANTICONV]. na/ca/glu down.",
 "VALPROATE": "Broad spectrum; enhances GABA, Na-channel effects, reduces excitatory transmission [OCW_HST151_ANTICONV,WIKI_VALPROATE]. gabaA up, na/glu down.",
 "LEVETIRACETAM": "Binds synaptic vesicle protein SV2A, modulates neurotransmitter (Ca-dependent) release [WIKI_LEVETIRACETAM]. ca/sv2a down (release).",
 "BENZO": "Positive allosteric modulator of GABA-A -> more Cl- conductance; anticonvulsant [WIKI_BENZODIAZEPINE,WIKI_GABAA]. gabaA up. (also a vestibular suppressant [WIKI_VERTIGO]).",
 "CANNABIS_THC_DOM":"THC:CBD = 80:20 blend of the THC and CBD vectors.",
 "CANNABIS_BALANCED":"THC:CBD = 50:50 blend.",
 "CANNABIS_CBD_DOM":"THC:CBD = 20:80 blend.",
 "NONE":"Base case: no substance; all knobs at baseline.",
 "SSRI_note":"",
}

def resolve(names):
    """Combine one or more substances multiplicatively (multipliers) / additively (tones)."""
    glu=gabaA=gabaB=na=ca=cox=ach=noise=sv2a=exc_obs=1.0; ht1a=ht2a=cb1=0.0
    for nm in names:
        f = SUBS[nm]
        glu*=f.get("glu",1.0); gabaA*=f.get("gabaA",1.0); gabaB*=f.get("gabaB",1.0)
        na*=f.get("na",1.0); ca*=f.get("ca",1.0); cox*=f.get("cox",1.0); ach*=f.get("ach",1.0)
        noise*=f.get("noise",1.0); sv2a*=f.get("sv2a",1.0); exc_obs*=f.get("exc_obs",1.0)
        ht1a+=f.get("ht1a",0.0); ht2a+=f.get("ht2a",0.0); cb1+=f.get("cb1",0.0)
    return dict(glu=glu,gabaA=gabaA,gabaB=gabaB,na=na,ca=ca,cox=cox,ach=ach,noise=noise,sv2a=sv2a,
                exc_obs=exc_obs,ht1a=ht1a,ht2a=ht2a,cb1=cb1)

if __name__=="__main__":
    for nm in SUBS: print(f"{nm:18s}", resolve([nm]))
