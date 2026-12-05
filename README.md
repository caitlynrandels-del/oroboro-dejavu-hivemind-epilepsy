<!-- This is the repository README. It is the same plain-language guide as README_PLAIN.md. -->

# Oroboro — déjà vu × hive-mind × epilepsy (+ vertigo, tooth pain, ENT, and substances)

**Plain-language guide. Speculative architecture-testbed modeling only — NOT medical advice, NO clinical claims, and NO dosing
information. The "substances" are abstract knobs in a toy model, not treatments.**

**Run report (Page):** [Oroboro: déjà vu × hive mind × epilepsy (+ vertigo, tooth, ENT, substances)](https://cursor.com/canvas/store-769d6fe5-af03-4d1f-9e5b-cad2b9a24cc0/932f30ee-f447-4eca-af68-a73c2c4d1f1f).
Also see `ATTRIBUTION.md` for third-party licenses (CHB-MIT is ODC-By 1.0; Siena is CC BY 4.0).

## What this is
A single 3-D simulation — a "fish tank" — that puts four ideas in one place and lets them interact:
1. **Hive mind / synchronization** — lots of little oscillators that can fall into step with each other (like a crowd clapping in
   rhythm). We measure how "in step" they are with the **Kuramoto order parameter R** and **phase-locking (PLV)**.
2. **Epilepsy** — brain regions that can tip from a quiet state into a loud, self-sustaining "seizure" burst, starting in the
   mesial temporal memory regions (where ~80% of temporal-lobe seizures begin).
3. **Déjà vu** — a "this feels familiar" signal (from the rhinal cortex) that fires **without** a matching "I actually remember
   this" signal (from the hippocampus). When familiarity is high but recollection doesn't match, we log a **déjà-vu event**. This
   is the "decoupled familiarity" idea from the open literature.
4. **Peripheral layers** added later at Caitlyn's request: **vertigo/vestibular**, **tooth pain (trigeminal)**, and **ENT**
   (sinuses, inner ear, nasal passages) as boundary/interface layers.

Everything updates **at the same time** (not stage-by-stage), regions are **spatially coupled** in 3-D, and the whole thing is
built on the Metastasis Sim Runner's existing "fish tank" template (found on the shared box at
`/workspace/oroboro-metastasis-ecosystem-bio` — reused, not rebuilt).

## The template pieces (all carried over)
- **Simultaneous update**: every agent decides its next step from one frozen snapshot of the whole tank, then all changes apply together.
- **Strings** (connections between regions) that carry tension, can **stretch, snap** (if two regions pull too hard in different
  directions) and **lock** (if they stay in phase long enough). Locked strings strengthen (Hebbian/LTP); over-tense strings snap.
- **Carpets / cilia**: each region is lined with hair-like oscillators. Signal **packets must land and cross**; coordinated
  "motile" carpets (sinonasal 10–20 Hz, hippocampal ependyma ~36 Hz) **sweep** packets away, disordered ones **trap** them. Inner-ear
  hair bundles are sensory (they bend, they don't beat) — a natural fit for the cilia layer.
- **Cell shading**: every agent has a shade split into four bands — **dark / quiet / active / overt** — and we check every step that
  the whole tank's band counts equal the sum of the regions' band counts (**whole = sum of parts**). This passed on **every step of
  every run** (0 failures).
- **Sponge + PIP (expandable boundary)**: when a region's pressure exceeds its capacity, a sponge soaks up the excess and overflow is
  routed to neighbours. If the sponge fills and pressure keeps coming, the **boundary grows** (the region expands) instead of
  hard-capping or failing. We call each growth a **PIP event**.
- **Launcher**: the same `oro` process (**current:** `launcher/oro`; **previous/backup:** `launcher/previous/oro`), with a job at `launcher/jobs/dejavu/main.py`. Both are `oro` 0.1.0 and byte-identical; current also includes `lib/gen_xcode.py` and the launcher docs. See `launcher/README.md` and `launcher/VERSIONS.md`.

## The Oroboro relational framework (Isolate → Reduce → Process → Delta Reconcile → Recombine)
Each step: **Isolate** (freeze the tank, slice each region out), **Reduce** (summarize each region), **Process** (compute every
agent's next state from the frozen snapshot + couplings), **Delta Reconcile** (check whole = sum of parts), **Recombine** (apply
everything together, merge the sponge/overflow/growth). These are marked `# ORO:` in `sim/engine.py`.

## What we fed it (all open sources — see `sources/SOURCES.md`)
- **Wikipedia** for every concept (déjà vu, temporal-lobe epilepsy, hive mind, synchronization, Kuramoto, global workspace, LTP,
  NMDA/GABA/5-HT/endocannabinoids, vertigo, vestibular system, hair cells, trigeminal nerve, toothache, sinuses, mucociliary
  clearance, the substances…).
- **CHB-MIT Scalp EEG Database** (PhysioNet, open licence): we parsed all 24 case summaries (**198 seizures**, median **45.5 s**) and
  computed real **Kuramoto R / PLV** on two freely downloadable EEG files for interictal vs pre-ictal vs ictal windows. These anchor
  the hive-synchrony targets. (Siena, TUH, NEMAR/OpenNeuro metadata also pulled.)
- **MIT OpenCourseWare** pharmacology (anticonvulsant mechanisms) and neuroscience (declarative memory, familiarity vs recollection, LTP).
- **Open abstracts** for déjà vu (rhinal–hippocampal coupling), epileptic vertigo, trigeminal referred pain, cilia frequencies, and
  the **CBD seizure RCTs**.
- **Frontiers 2024 meta-analysis** on déjà-vu prevalence (verified below).
- Epidemiology (GBD/WHO/Chen/Kwan/trigger surveys) carried from the existing `oroboro-epilepsy-sim`.

Every parameter is labelled **DIRECT** (from a source), **DERIVED** (computed from sources), or **ASSUME** (a modelling guess, often
with the *direction* anchored to a cited mechanism). Of 87 parameters: 7 DIRECT, 5 DERIVED, 75 ASSUME. See `sim/parameters.csv`.

## The Frontiers 2024 numbers (verified)
Caitlyn quoted ~74% / 62% / 22%. The paper (PMC11223632) reports **non-ictal 0.74 (95% CI 0.67–0.79), interictal 0.62 (0.48–0.75),
ictal 0.22 (0.15–0.32)** — so her figures are **exactly right**. We use these as the real-world anchor for the three déjà-vu regimes.

## What happened (headline results, fixed seeds 0–2, `reconcile` clean everywhere)
1. **The three regimes separate the way the brain literature says they should.** Baseline: quiet, no déjà vu. **Interictal**: brief
   rhinal-only discharges fire **familiarity above recollection** → **déjà-vu events with a large familiarity–recollection mismatch
   (up to ~0.46)** and **no** full seizure — the decoupled-familiarity picture. **Ictal**: strong mesial ERC+HPC drive → seizures,
   déjà vu, and lots of boundary growth.
2. **PIP boundary growth is a seizure signature.** Untreated ictal produced **~25 PIP growth events** per 40 s; baseline and the
   anticonvulsant scenario produced **0**. The boundary expanded rather than failing — the sponge/overflow worked.
3. **The anticonvulsant-like GABA boost shuts it down.** A GABA-A boost cut ictal fraction from 0.07 to ~0.00, déjà-vu events to 0,
   and PIP events to 0 — the model's built-in sanity check that the inhibition knob does what inhibition should.
4. **Hive synchrony tracks state.** Global R rises from ~0.29 (baseline/interictal) to ~0.38–0.95 peaks in ictal — the same
   direction as the CHB-MIT windows (interictal theta R ≈ 0.44, ictal ≈ 0.54). Locked strings and snaps are far more frequent in ictal.
5. **The peripheral layers couple.** A vestibular drive raised vestibular-cortex (PIVC) activity (0.082→0.103 at rest, 0.120→0.142 in
   ictal); a tooth/sinus drive raised trigeminal (TRG) activity (0.085→0.169). Sinus pressure refers to the tooth layer and can push
   ENT boundary growth. All speculative.
6. **Substances behave sensibly as model knobs** (speculative; not clinical). NSAIDs (ibuprofen/naproxen) and SSRI ≈ no change (good
   internal controls — they have no central excitability knob). Psilocybin is slightly *more* excitable (5-HT2A). Cannabinoids and the
   classic anticonvulsants **reduce** the seizure burden; **CBD-dominant cannabis, valproate, lamotrigine, and benzodiazepine** reduce
   it most — consistent with the open evidence (e.g. the CBD RCTs). Combinations are explored in the sweep.

## Substance conditions
A curated panel (base + 14 singles incl. three THC:CBD cannabis profiles + 10 pairs + 4 triples) was run on the ictal scenario
(`results/v1/`). A **full combinatorial sweep** — every subset of 10 agents (**1,024** combinations), 2 seeds each, shorter 24 s
horizon to stay tractable — runs in the background to `results/full_sweep/` and is analyzed for **non-additive interactions** (observed
vs the additive expectation of the singles) with synergy/antagonism rankings. See the Full Sweep section below / on the Page for its
status and findings.

## Where the files are
```
sources/     all open sources (wikipedia/, abstracts/, datasets/ incl. CHB-MIT, ocw/) + SOURCES.md
model/       params.py (labelled parameters), substances.py (receptor-target knobs), MAPPING.md
sim/         engine.py (the tank), metrics.py, run_v1.py, full_sweep.py, analyze_sweep.py, figures.py
             parameters.csv / parameters.json (every parameter with its DIRECT/DERIVED/ASSUME label)
results/     data_grounding/ (CHB-MIT R/PLV), v1/ (scenarios + substance panel + metrics_table.csv), full_sweep/
figures/     fig1 scenarios · fig2 PIP/strings/shading · fig3 peripheral · fig4 substance heatmap · fig5 CHB-MIT grounding
launcher/    current oro 0.1.0 + lib/ + jobs/dejavu; backup at launcher/previous/
RESULTS_SUMMARY.md, README_PLAIN.md
```

## Big caveats
This is an **architecture testbed**, not a brain and not a clinical tool. Most numbers are assumptions; the sources constrain
*structure and direction*, not exact values. "Synergy" between substances is a property of this toy model only. Nothing here is
medical advice or a dosing recommendation. CHB-MIT values come from one pediatric case's two files — illustrative, not a population.

## Full combinatorial sweep (completed)
Every subset of a 10-agent set — **1,024 combinations**, 2 seeds each, on a reduced 24 s horizon to keep it tractable (documented
reduction) — was run on the ictal scenario and checkpointed to `results/full_sweep/`. The whole-equals-sum-of-parts reconciliation
held on **all 1,024** runs (0 failures). Each mix is compared to the **additive expectation** built from its single-agent effects.
- **854/1024** subsets reach near-complete seizure control (ictal fraction < 0.005 and no boundary growth). The smallest are any
  single agent **+ benzodiazepine** (2 agents), or **THC+CBD+psilocybin** (3 agents, cannabinoids+psychedelic, no classic ASM).
- **Sub-additive saturation (apparent "antagonism")** is the dominant pattern: once a mix hits the control floor, adding more agents
  does almost nothing — diminishing returns. The largest additive-gap pairs (lamotrigine+benzo, valproate+benzo, CBD+benzo) are just
  this ceiling, not true interference.
- **Super-additive synergy** shows up on the **hive-synchrony axis**: **psilocybin + an anticonvulsant** drives hive order R *below*
  the additive prediction (psilocybin+carbamazepine observed R 0.08 vs additive 0.18; psilocybin+lamotrigine 0.07 vs 0.15) — the
  5-HT2A desynchronization and the excitability reduction compound non-linearly.
Rankings and the full table: `results/full_sweep/interaction_rankings.json`, `interactions.csv`, `sweep_results.csv`.
(Speculative model-internal "synergy" only — no clinical meaning, no dosing advice.)

## Copyright / License
Copyright (c) 2026 Caitlyn Connor Randels. All rights reserved.

Viewing and interacting with the site at https://ccrandels.com/ is permitted. Copying, modifying, redistributing, or reusing the code, design, data, or concepts (including Oroboro, Orb logic, Unified System, and RMF) without written permission is prohibited.
