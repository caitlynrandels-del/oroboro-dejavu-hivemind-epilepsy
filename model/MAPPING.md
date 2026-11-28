# MAPPING — model structure, the Oroboro relational framework, and the layer↔mechanism map

**Speculative architecture-testbed modeling only. No clinical claims, no medical/dosing advice.**

## The 3D "fish tank" (reused template)
Eight ellipsoid **regions** sit in a unit cube (`sim/engine.py:REGIONS`), reusing the Metastasis Sim Runner's bio-grounded ecosystem
template (`/workspace/oroboro-metastasis-ecosystem-bio`): 3D geometry, one-snapshot **simultaneous update**, string-like connections
with tension/stretch/snap/lock, ciliated **carpets** that packets must land on and cross (sweep/trap), 4-band **cell shading** with
whole-equals-sum-of-parts checks, a **sponge** reservoir with controlled overflow and **PIP** (expandable) boundaries, and the same
`oro` **launcher** process.

Regions: **ERC** entorhinal, **PRC** perirhinal, **HPC** hippocampus, **AMY** amygdala (the mesial-temporal memory core), **NEO**
temporal neocortex (the global-workspace broadcaster), **PIVC** parieto-insular vestibular cortex, **TRG** trigeminal relay, **ENT**
sinonasal / middle-ear boundary cavity. Each region holds many phase-oscillator / neural-mass **agents** at 3D positions.
Three external **peripheral input nodes** drive the tank: **VEST** (inner-ear head motion), **TOOTH** (pulp nociception), **SINUS**.

## Oroboro relational steps (Isolate → Reduce → Process → Delta Reconcile → Recombine)
Marked `# ORO:` in `sim/engine.py`. Every model month/step:
1. **ISOLATE** — `snapshot()` freezes the whole tank; each region's agents are sliced out independently (no region sees another
   region's *new* state this step).
2. **REDUCE** — `reduce()` compresses each region to K-part summaries: mean activity, Kuramoto order parameter, pressure, chemistry.
3. **PROCESS** — `step()` computes every agent's next phase / activity / chemistry from that single frozen snapshot plus string,
   field (ephaptic) and carpet coupling. This is the simultaneous (not stage-by-stage) update.
4. **DELTA RECONCILE** — `reconcile()` checks, every recorded step, that whole-tank observables equal the sum over the K = 8 regions
   (shading-band counts and total activity mass); mismatches increment `recon_bad` (0 across all runs here).
5. **RECOMBINE** — updates are written together; the sponge merges absorption + controlled overflow + PIP growth; strings re-lock /
   snap. The frozen parts are recombined into the next whole.

## Layer ↔ mechanism map (every strength is labelled in `sim/parameters.csv`)
| Layer | Model object | Grounding (open source) | Label |
|---|---|---|---|
| **Hive / synchronization** | Kuramoto phase oscillators per agent in the theta band; regional order parameter R; critical coupling K_c = 2/(π g(0)) | human theta 4–7 Hz [WIKI_THETA]; Kuramoto K_c [WIKI_KURAMOTO]; déjà vu = ↑rhinal–hippocampal correlation [PMID21924679]; memory = rhinal–hippocampal ~40 Hz sync then desync [PMID11694886]; global workspace broadcast [WIKI_GWT] | DERIVED K_c; ASSUME coupling |
| **Excitability / foci** | neural-mass activity with bistable low/high branches; mesial-temporal ERC+HPC focus; ictal if A>0.6 & R>0.5; slow adaptation z ends episodes | 80% of TLE is mesial, ~80% of temporal seizures begin mesially [WIKI_TLE]; seizures = "abnormal synchronous activity" [OCW_HST151_ANTICONV]; sync/desync dynamics [PMID23184516]; episode length checked vs CHB-MIT durations | DIRECT 0.80; ASSUME shifts |
| **Chemistry** | glutamate(+NMDA Mg²⁺ gate, AMPA), GABA-A, GABA-B, endocannabinoid (retrograde), 5-HT1A/2A, ACh, PGE2 | NMDA Mg²⁺ block [WIKI_NMDA]; GABA-A Cl⁻ [WIKI_GABAA]; retrograde eCB/CB1 suppress glutamate & GABA [WIKI_ECB,WIKI_CB1]; 5-HT1A inhibitory / 5-HT2A excitatory densities [WIKI_5HT1A,WIKI_5HT2A]; ACh & theta [WIKI_THETA]; COX→PGE2 [WIKI_COX,WIKI_PGE2] | ASSUME magnitudes |
| **Strings** | edges between regions; Hebbian weight (LTP/LTD) gated by NMDA+ACh; PLV running mean → **lock**; tension=(W/W0)·\|ΔA\| → **snap**; refractory reconnect | Hebbian/LTP [WIKI_LTP,WIKI_HEBB,OCW_901_DECL]; lock PLV 0.9 from template | ASSUME; TEMPLATE lock |
| **Carpets / cilia** | per-region hair oscillators; motile (ENT sinonasal 10–20 Hz; HPC ependyma-like 36.4 Hz rodent proxy) sweep; sensory (vestibular, cortical) trap/sense; packets must **land** then **cross** | sinonasal cilia 10–20 beats/s [WIKI_MUCOCILIARY]; ~200 cilia/cell, metachronal [WIKI_CILIUM]; ependyma 36.4 Hz [OCALLAGHAN2012]; vestibular hair bundles sensory [WIKI_HAIRCELL] | DIRECT/DERIVED freqs; ASSUME strengths |
| **Shading** | per-agent continuous shade → 4 cel bands dark/quiet/active/overt at 0.2/0.4/0.7; whole = Σ parts each step | template CELL_SHADING | TEMPLATE |
| **Sponge / PIP** | per-region pressure vs capacity; sponge absorbs excess, drains, relieves drive; controlled overflow along strings; sponge >95% full + persisting excess → **boundary grows** (radius ×1.04, no hard cap) | template SPONGE_MODULE; ENT cavities as pressure buffers / barotrauma [WIKI_BAROTRAUMA,WIKI_EUSTACHIAN] | TEMPLATE/ASSUME |
| **Déjà vu read-out** | familiarity = f(ERC+PRC activity, ACh); recollection = f(HPC activity × locked rhinal–hippocampal coupling); **déjà vu event** when familiarity>0.5 and (familiarity−recollection)>0.3 | decoupled-familiarity account [PMID11884648,22957231]; ERC→déjà vu, PRC→reminiscence [PMID15365137]; PRC lesion→selective familiarity loss [PMID17905870]; prevalences [FRONTIERS2024] | ASSUME thresholds |
| **Vertigo layer** | VEST→PIVC drive; PIVC↔NEO & PIVC↔ERC strings; PIVC↔ENT | vestibular→PIVC, temporal EEG 79.8% in epileptic vertigo [PMID25795644,28109990,21223979,11810147] | ASSUME strengths |
| **Tooth layer** | TOOTH→TRG; trigeminal convergence TRG↔AMY/NEO; SINUS→TOOTH referral; PGE2 sensitisation, lowered by COX inhibition | referred pain via trigeminal convergence [PMID30847968,WIKI_REFERRED]; maxillary sinus → upper teeth [WIKI_TOOTHACHE] | ASSUME strengths |
| **ENT boundary** | ENT cavity is a ciliated boundary buffer; SINUS pressure pushes ENT; when local capacity is exceeded it forces PIP growth | sinus/middle-ear pressure, mucociliary clearance, barotrauma [WIKI_SINUSES,WIKI_MUCOCILIARY,WIKI_BAROTRAUMA] | ASSUME |
| **Substances** | relative modulation factors on the chemistry/excitability knobs (CB1, 5-HT2A/1A, COX, GABA-A, Na/Ca, SV2A) — NOT doses | receptor targets per agent (see `model/substances.py` SUBSTANCE_NOTES and SOURCES §1–2) | ASSUME magnitudes, anchored direction |

## Scenarios
`baseline` (quiet), `interictal` (brief rhinal-only discharges sparing HPC → familiarity misfires = déjà vu), `ictal` (strong mesial
ERC+HPC drive → seizures, PIP growth, snaps), `ictal_vestibular` / `ictal_tooth` (peripheral drive added), `anticonvulsant` (ictal +
GABA-A boost). Substances are layered on the `ictal` scenario so suppression/synergy is visible.
