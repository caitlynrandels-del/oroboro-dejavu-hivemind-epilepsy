# Full combinatorial substance sweep — summary
Speculative architecture-testbed modeling only. No clinical claims, no dosing advice. "Synergy"/"antagonism" are model-internal.

- Set: THC, CBD, PSILOCYBIN, IBUPROFEN, SSRI, CARBAMAZEPINE, LAMOTRIGINE, VALPROATE, LEVETIRACETAM, BENZO (10 agents).
- Ran **every subset** = 2^10 = **1,024** combinations (incl. empty set = base), **2 seeds** each, on the **ictal** scenario, at a
  **reduced 24 s horizon** (v1 uses 40 s) to stay tractable. Parallel across CPU cores; checkpointed to `partials/`; resumable.
- Reconciliation (whole = sum of parts): **0 failures across all 1,024**.
- **854/1024** subsets reach near-complete seizure control (ictal_frac < 0.005 and PIP < 0.5). Smallest: any single + BENZO (size 2);
  THC+CBD+PSILOCYBIN (size 3, no classic ASM).
- Non-additive interactions (observed vs additive expectation of singles):
  - **Saturation / diminishing returns** dominates seizure-burden metrics (floor at full control). Largest additive gaps:
    LAMOTRIGINE+BENZO, VALPROATE+BENZO, CBD+BENZO (observed 0 PIP vs strongly-negative additive predictions).
  - **Super-additive synergy on hive desynchronization**: PSILOCYBIN+CARBAMAZEPINE (R 0.08 vs additive 0.18),
    PSILOCYBIN+LAMOTRIGINE (0.07 vs 0.15), PSILOCYBIN+VALPROATE (0.07 vs 0.10).
- Files: `sweep_results.csv/json`, `interactions.csv/json`, `interaction_rankings.json`, `partials/*.json`.
