# RESULTS_SUMMARY — v1

**Speculative architecture-testbed modeling only. No clinical claims, no dosing advice.** Fixed seeds 0–2. Reconciliation (whole = sum of parts) passed on every step of every run (total recon_bad = 0).

## CHB-MIT grounding (open PhysioNet data)
- Parsed **198 seizures** across 24 cases; duration median **45.5 s**, mean 58.6 s, range 6–752 s (used to set the adaptation time constant so model episodes land in range).
- Kuramoto R / PLV across states (chb01, 18 bipolar channels):
  - interictal : theta R=0.44 PLV=0.27 | beta R=0.31 | gamma PLV=0.25
  - preictal   : theta R=0.44 PLV=0.27 | beta R=0.31 | gamma PLV=0.55
  - ictal      : theta R=0.54 PLV=0.42 | beta R=0.32 | gamma PLV=0.29
  - postictal  : theta R=0.44 PLV=0.28 | beta R=0.26 | gamma PLV=0.82
  - Takeaway: **ictal theta R (0.54) > interictal (0.44)**, and gamma PLV rises into the post-ictal window — the direction the model reproduces.

## Scenario results (per 40 s, mean of 3 seeds)
| scenario | ictal_frac | déjà-vu events | PIP growth | snaps | R median | PIVC act | TRG act |
|---|---|---|---|---|---|---|---|
| S1_baseline | 0.000 | 0.0 | 0.0 | 0.0 | 0.29 | 0.082 | 0.085 |
| S2_interictal | 0.043 | 1.0 | 0.7 | 9.0 | 0.29 | 0.088 | 0.087 |
| S3_ictal | 0.070 | 1.0 | 24.7 | 6.7 | 0.38 | 0.120 | 0.120 |
| S4_ictal_vestibular | 0.070 | 1.0 | 24.7 | 6.3 | 0.39 | 0.142 | 0.120 |
| S5_ictal_tooth | 0.070 | 1.0 | 24.7 | 6.3 | 0.39 | 0.121 | 0.188 |
| S6_anticonvulsant_GABA | 0.004 | 0.0 | 0.0 | 0.0 | 0.36 | 0.073 | 0.069 |
| S7_baseline_vestibular | 0.000 | 0.0 | 0.0 | 0.0 | 0.29 | 0.103 | 0.085 |
| S8_baseline_tooth_sinus | 0.000 | 0.0 | 0.0 | 0.0 | 0.30 | 0.084 | 0.169 |

Notes: interictal shows familiarity–recollection mismatch up to ~0.46 with no full seizure (decoupled familiarity → déjà vu). Vestibular drive raises PIVC (0.120→0.142 ictal; 0.082→0.103 rest); tooth/sinus drive raises TRG (0.085→0.169). GABA boost zeroes ictal fraction, déjà vu and PIP.

## Substance panel on the ictal scenario (mean of 3 seeds), sorted by seizure burden (PIP events)
| condition | kind | ictal_frac | déjà-vu | PIP growth | snaps | R med | gabaA | glu | ecb |
|---|---|---|---|---|---|---|---|---|---|
| SSRI+PSILOCYBIN | pair | 0.065 | 1.0 | 26.0 | 2.0 | 0.06 | 0.20 | 0.20 | 0.07 |
| PSILOCYBIN | single | 0.066 | 1.0 | 25.7 | 3.3 | 0.06 | 0.20 | 0.20 | 0.07 |
| SSRI | single | 0.071 | 1.0 | 25.7 | 6.0 | 0.30 | 0.19 | 0.19 | 0.06 |
| NONE | single | 0.070 | 1.0 | 24.7 | 6.7 | 0.38 | 0.19 | 0.19 | 0.06 |
| IBUPROFEN | single | 0.070 | 1.0 | 24.7 | 6.7 | 0.39 | 0.19 | 0.19 | 0.06 |
| NAPROXEN | single | 0.070 | 1.0 | 24.7 | 6.7 | 0.39 | 0.19 | 0.19 | 0.06 |
| THC+PSILOCYBIN | pair | 0.057 | 1.0 | 11.7 | 5.3 | 0.05 | 0.18 | 0.18 | 0.03 |
| LEVETIRACETAM | single | 0.045 | 1.0 | 9.0 | 4.3 | 0.37 | 0.16 | 0.13 | 0.02 |
| CARBAMAZEPINE | single | 0.044 | 1.0 | 8.3 | 1.3 | 0.48 | 0.23 | 0.23 | 0.02 |
| SSRI+CARBAMAZEPINE | pair | 0.047 | 1.0 | 8.3 | 1.3 | 0.39 | 0.23 | 0.23 | 0.03 |
| THC | single | 0.033 | 1.0 | 4.7 | 3.3 | 0.31 | 0.15 | 0.15 | 0.01 |
| CANNABIS_THC_DOM | single | 0.032 | 1.0 | 4.3 | 3.3 | 0.33 | 0.16 | 0.15 | 0.01 |
| CANNABIS_BALANCED | single | 0.030 | 1.0 | 4.3 | 3.0 | 0.35 | 0.16 | 0.15 | 0.01 |
| CANNABIS_CBD_DOM | single | 0.032 | 1.0 | 4.3 | 3.0 | 0.37 | 0.16 | 0.14 | 0.01 |
| CBD | single | 0.033 | 1.0 | 4.0 | 3.3 | 0.38 | 0.16 | 0.13 | 0.01 |
| VALPROATE | single | 0.024 | 1.0 | 3.0 | 2.3 | 0.40 | 0.17 | 0.17 | 0.01 |
| IBUPROFEN+VALPROATE | pair | 0.024 | 1.0 | 3.0 | 2.3 | 0.40 | 0.17 | 0.17 | 0.01 |
| LAMOTRIGINE | single | 0.023 | 1.0 | 1.3 | 1.0 | 0.45 | 0.20 | 0.17 | 0.01 |
| BENZO | single | 0.004 | 0.0 | 0.0 | 0.0 | 0.36 | 0.13 | 0.13 | 0.00 |
| CBD+BENZO | pair | 0.002 | 0.0 | 0.0 | 0.0 | 0.35 | 0.13 | 0.11 | 0.00 |
| CARBAMAZEPINE+LAMOTRIGINE | pair | 0.010 | 0.0 | 0.0 | 0.0 | 0.56 | 0.26 | 0.22 | 0.01 |
| VALPROATE+LAMOTRIGINE | pair | 0.004 | 0.0 | 0.0 | 0.0 | 0.46 | 0.20 | 0.17 | 0.00 |
| CBD+VALPROATE | pair | 0.003 | 0.0 | 0.0 | 0.0 | 0.39 | 0.16 | 0.13 | 0.00 |
| THC+BENZO | pair | 0.002 | 0.0 | 0.0 | 0.0 | 0.29 | 0.13 | 0.13 | 0.00 |
| PSILOCYBIN+BENZO | pair | 0.001 | 0.0 | 0.0 | 0.0 | 0.06 | 0.14 | 0.14 | 0.00 |
| VALPROATE+LAMOTRIGINE+BENZO | triple | 0.000 | 0.0 | 0.0 | 0.0 | 0.40 | 0.16 | 0.14 | 0.00 |
| CBD+BENZO+VALPROATE | triple | 0.000 | 0.0 | 0.0 | 0.0 | 0.35 | 0.12 | 0.11 | 0.00 |
| THC+CBD+PSILOCYBIN | triple | 0.001 | 0.3 | 0.0 | 0.7 | 0.05 | 0.16 | 0.14 | 0.01 |
| SSRI+PSILOCYBIN+BENZO | triple | 0.000 | 0.0 | 0.0 | 0.0 | 0.05 | 0.14 | 0.14 | 0.00 |

**Reading (speculative):** ibuprofen / naproxen / SSRI ≈ base (no central knob) — internal controls; psilocybin slightly higher burden (5-HT2A); THC/CBD/cannabis profiles and classic ASMs lower it; valproate, lamotrigine, CBD-dominant cannabis, and benzodiazepine (and their mixes) lower it most. Full-subset interactions (synergy/antagonism) are in `results/full_sweep/` (Full Sweep section).