# SOURCES — Oroboro déjà vu × hive-mind × epilepsy × ENT testbed

**Speculative architecture-testbed modeling only. No clinical claims, no medical or dosing advice.**
All sources below are open access, public-domain, openly licensed, or abstract/metadata only. No paywalled full texts were used and
no login-gated large signal downloads were made. Retrieved 28 Nov 2026 (America/Denver). Raw copies are under `sources/`.

How a source is *used* is labelled in `sim/parameters.csv` / `model/params.py` and `model/substances.py`:
**DIRECT** = number taken as published · **DERIVED** = computed from direct inputs · **ASSUME** = modelling assumption (often
direction-anchored to the mechanism statement cited). Nothing here was invented; where a value could not be grounded it is ASSUME.

## 1. Concepts / mechanisms — Wikipedia (CC BY-SA 4.0; local copies in `sources/wikipedia/*.txt`)
| Key | Article | URL |
|---|---|---|
| WIKI_DEJAVU | Déjà vu | https://en.wikipedia.org/wiki/Déjà_vu |
| WIKI_TLE | Temporal lobe epilepsy | https://en.wikipedia.org/wiki/Temporal_lobe_epilepsy |
| WIKI_EPILEPSY | Epilepsy | https://en.wikipedia.org/wiki/Epilepsy |
| WIKI_FOCAL | Focal seizure | https://en.wikipedia.org/wiki/Focal_seizure |
| WIKI_HIVE | Hive mind | https://en.wikipedia.org/wiki/Hive_mind |
| WIKI_COLLECTIVE | Collective consciousness | https://en.wikipedia.org/wiki/Collective_consciousness |
| WIKI_SYNC | Synchronization | https://en.wikipedia.org/wiki/Synchronization |
| WIKI_NEURALOSC | Neural oscillation | https://en.wikipedia.org/wiki/Neural_oscillation |
| WIKI_KURAMOTO | Kuramoto model (K_c = 2/(π g(0))) | https://en.wikipedia.org/wiki/Kuramoto_model |
| WIKI_GWT | Global workspace theory | https://en.wikipedia.org/wiki/Global_workspace_theory |
| WIKI_THETA | Theta wave (human 4–7 Hz; atropine-sensitive) | https://en.wikipedia.org/wiki/Theta_wave |
| WIKI_GAMMA | Gamma wave (30–100 Hz, 40 Hz) | https://en.wikipedia.org/wiki/Gamma_wave |
| WIKI_LTP | Long-term potentiation | https://en.wikipedia.org/wiki/Long-term_potentiation |
| WIKI_LTD | Long-term depression | https://en.wikipedia.org/wiki/Long-term_depression |
| WIKI_HEBB | Hebbian theory | https://en.wikipedia.org/wiki/Hebbian_theory |
| WIKI_STDP | Spike-timing-dependent plasticity | https://en.wikipedia.org/wiki/Spike-timing-dependent_plasticity |
| WIKI_NMDA | NMDA receptor (Mg²⁺ block) | https://en.wikipedia.org/wiki/NMDA_receptor |
| WIKI_AMPA | AMPA receptor | https://en.wikipedia.org/wiki/AMPA_receptor |
| WIKI_GABAA | GABA-A receptor | https://en.wikipedia.org/wiki/GABAA_receptor |
| WIKI_GABAB | GABA-B receptor | https://en.wikipedia.org/wiki/GABAB_receptor |
| WIKI_GLU | Glutamate (neurotransmitter) | https://en.wikipedia.org/wiki/Glutamate_(neurotransmitter) |
| WIKI_GABA | gamma-Aminobutyric acid | https://en.wikipedia.org/wiki/Gamma-Aminobutyric_acid |
| WIKI_5HT1A | 5-HT1A receptor | https://en.wikipedia.org/wiki/5-HT1A_receptor |
| WIKI_5HT2A | 5-HT2A receptor | https://en.wikipedia.org/wiki/5-HT2A_receptor |
| WIKI_ACH | Acetylcholine | https://en.wikipedia.org/wiki/Acetylcholine |
| WIKI_DA | Dopamine | https://en.wikipedia.org/wiki/Dopamine |
| WIKI_ECB | Endocannabinoid system (retrograde) | https://en.wikipedia.org/wiki/Endocannabinoid_system |
| WIKI_CB1 | Cannabinoid receptor type 1 | https://en.wikipedia.org/wiki/Cannabinoid_receptor_type_1 |
| WIKI_CB2 | Cannabinoid receptor type 2 | https://en.wikipedia.org/wiki/Cannabinoid_receptor_type_2 |
| WIKI_ANTICONV | Anticonvulsant | https://en.wikipedia.org/wiki/Anticonvulsant |
| WIKI_PRC | Perirhinal cortex | https://en.wikipedia.org/wiki/Perirhinal_cortex |
| WIKI_ERC | Entorhinal cortex | https://en.wikipedia.org/wiki/Entorhinal_cortex |
| WIKI_HPC | Hippocampus | https://en.wikipedia.org/wiki/Hippocampus |
| WIKI_RECOG | Recognition memory (familiarity vs recollection) | https://en.wikipedia.org/wiki/Recognition_memory |
| WIKI_EPHAPTIC | Ephaptic coupling | https://en.wikipedia.org/wiki/Ephaptic_coupling |
| WIKI_KINDLING | Kindling model of epilepsy | https://en.wikipedia.org/wiki/Kindling_model |
| WIKI_SEIZTHR | Seizure threshold | https://en.wikipedia.org/wiki/Seizure_threshold |
| WIKI_CSD | Cortical spreading depression | https://en.wikipedia.org/wiki/Cortical_spreading_depression |
| **ENT / vertigo / tooth layers** | | |
| WIKI_VERTIGO | Vertigo (BPPV 32%, Ménière 12%, migraine link) | https://en.wikipedia.org/wiki/Vertigo |
| WIKI_VESTIBULAR | Vestibular system (cupula T1≈5 ms, T2≈20 s) | https://en.wikipedia.org/wiki/Vestibular_system |
| WIKI_VESTIBCTX | Vestibular cortex | https://en.wikipedia.org/wiki/Vestibular_cortex |
| WIKI_HAIRCELL | Hair cell (sensory, non-motile bundles) | https://en.wikipedia.org/wiki/Hair_cell |
| WIKI_KINOCILIUM | Kinocilium | https://en.wikipedia.org/wiki/Kinocilium |
| WIKI_SCC | Semicircular canals | https://en.wikipedia.org/wiki/Semicircular_canals |
| WIKI_INSULA | Insular cortex | https://en.wikipedia.org/wiki/Insular_cortex |
| WIKI_BPPV | Benign paroxysmal positional vertigo | https://en.wikipedia.org/wiki/Benign_paroxysmal_positional_vertigo |
| WIKI_MENIERE | Ménière's disease | https://en.wikipedia.org/wiki/Ménière's_disease |
| WIKI_TOOTHACHE | Toothache (sinusitis referral to upper teeth) | https://en.wikipedia.org/wiki/Toothache |
| WIKI_TRIGEMINAL | Trigeminal nerve | https://en.wikipedia.org/wiki/Trigeminal_nerve |
| WIKI_REFERRED | Referred pain (convergence) | https://en.wikipedia.org/wiki/Referred_pain |
| WIKI_TN | Trigeminal neuralgia | https://en.wikipedia.org/wiki/Trigeminal_neuralgia |
| WIKI_SINUSES | Paranasal sinuses | https://en.wikipedia.org/wiki/Paranasal_sinuses |
| WIKI_MUCOCILIARY | Mucociliary clearance (cilia 10–20 beats/s) | https://en.wikipedia.org/wiki/Mucociliary_clearance |
| WIKI_CILIUM | Cilium (~200 motile cilia/cell; metachronal) | https://en.wikipedia.org/wiki/Cilium |
| WIKI_NASAL | Nasal cavity | https://en.wikipedia.org/wiki/Nasal_cavity |
| WIKI_INNEREAR | Inner ear | https://en.wikipedia.org/wiki/Inner_ear |
| WIKI_EUSTACHIAN | Eustachian tube | https://en.wikipedia.org/wiki/Eustachian_tube |
| WIKI_BAROTRAUMA | Barotrauma (pressure/boundary) | https://en.wikipedia.org/wiki/Barotrauma |
| WIKI_TINNITUS | Tinnitus (somatosensory modulation 30%) | https://en.wikipedia.org/wiki/Tinnitus |
| **Substances** | | |
| WIKI_THC | Tetrahydrocannabinol (CB1 Ki 40.7 nM, CB2 36 nM) | https://en.wikipedia.org/wiki/Tetrahydrocannabinol |
| WIKI_CBD | Cannabidiol (Epidiolex; Ca²⁺; GPR55) | https://en.wikipedia.org/wiki/Cannabidiol |
| WIKI_CANNABIS | Cannabis (drug) | https://en.wikipedia.org/wiki/Cannabis_(drug) |
| WIKI_PSILOCYBIN | Psilocybin | https://en.wikipedia.org/wiki/Psilocybin |
| WIKI_PSILOCIN | Psilocin (5-HT2A agonist) | https://en.wikipedia.org/wiki/Psilocin |
| WIKI_IBUPROFEN | Ibuprofen (non-selective COX) | https://en.wikipedia.org/wiki/Ibuprofen |
| WIKI_NSAID | NSAID | https://en.wikipedia.org/wiki/Nonsteroidal_anti-inflammatory_drug |
| WIKI_NAPROXEN | Naproxen | https://en.wikipedia.org/wiki/Naproxen |
| WIKI_COX | Cyclooxygenase | https://en.wikipedia.org/wiki/Cyclooxygenase |
| WIKI_PGE2 | Prostaglandin E2 | https://en.wikipedia.org/wiki/Prostaglandin_E2 |
| WIKI_SSRI | SSRI | https://en.wikipedia.org/wiki/Selective_serotonin_reuptake_inhibitor |
| WIKI_SEROTONIN | Serotonin | https://en.wikipedia.org/wiki/Serotonin |
| WIKI_CARBAMAZEPINE | Carbamazepine | https://en.wikipedia.org/wiki/Carbamazepine |
| WIKI_LAMOTRIGINE | Lamotrigine | https://en.wikipedia.org/wiki/Lamotrigine |
| WIKI_VALPROATE | Valproate | https://en.wikipedia.org/wiki/Valproate |
| WIKI_LEVETIRACETAM | Levetiracetam (SV2A) | https://en.wikipedia.org/wiki/Levetiracetam |
| WIKI_BENZODIAZEPINE | Benzodiazepine (GABA-A PAM) | https://en.wikipedia.org/wiki/Benzodiazepine |

## 2. Déjà vu / memory / vestibular / tooth — open abstracts (PubMed, metadata+abstract only; `sources/abstracts/`)
| Key (PMID) | Finding used | URL |
|---|---|---|
| FRONTIERS2024 (PMC11223632) | **Meta-analysis**: non-ictal déjà vu 0.74 (95% CI 0.67–0.79); interictal 0.62 (0.48–0.75); **ictal 0.22 (0.15–0.32)** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11223632/ |
| PMID15365137 | SEEG: déjà vu from entorhinal stimulation; reminiscence from perirhinal (familiarity vs recollection split) | https://pubmed.ncbi.nlm.nih.gov/15365137/ |
| PMID21924679 | Déjà vu = increased rhinal–hippocampal EEG correlation (theta/beta) → MTL co-operation, not rhinal alone | https://pubmed.ncbi.nlm.nih.gov/21924679/ |
| PMID11694886 | Memory formation = transient rhinal–hippocampal gamma (~40 Hz) synchronization then desynchronization | https://pubmed.ncbi.nlm.nih.gov/11694886/ |
| PMID11884648 | Déjà vu = isolated parahippocampal familiarity system firing (decoupled familiarity) | https://pubmed.ncbi.nlm.nih.gov/11884648/ |
| PMID22957231 | "Decoupled familiarity" hypothesis; déjà vu vs déjà vécu | https://pubmed.ncbi.nlm.nih.gov/22957231/ |
| PMID17905870 | PRC lesion sparing HPC → selective familiarity impairment (dual-process) | https://pubmed.ncbi.nlm.nih.gov/17905870/ |
| PMID23315620 | Epileptic vs physiological déjà vu; 73.5% neurology / 88% students had déjà vu | https://pubmed.ncbi.nlm.nih.gov/23315620/ |
| PMID23184516 | Synchronization/desynchronization in epilepsy (not simply hypersynchrony; resync at termination) | https://pubmed.ncbi.nlm.nih.gov/23184516/ |
| PMID25795644 | Systematic review of epileptic vertigo/dizziness; localized EEG temporal 79.8%, parietal 11.8% | https://pubmed.ncbi.nlm.nih.gov/25795644/ |
| PMID28109990 | Vertiginous seizures; temporo-parieto-occipital vestibular cortex (EEG/fMRI) | https://pubmed.ncbi.nlm.nih.gov/28109990/ |
| PMID11134394 | Epileptic vertigo with frontal vestibular representation | https://pubmed.ncbi.nlm.nih.gov/11134394/ |
| PMID21223979 | Thalamocortical vestibular system; PIVC core; projections incl. hippocampus | https://pubmed.ncbi.nlm.nih.gov/21223979/ |
| PMID11810147 | Vestibular projections to human cortex (PIVC), trisynaptic from hair cells | https://pubmed.ncbi.nlm.nih.gov/11810147/ |
| PMID30847968 | Referred jaw/craniofacial pain via trigeminal nucleus convergence | https://pubmed.ncbi.nlm.nih.gov/30847968/ |
| PMID9561860 | Human sinus-mucosa ciliary beat frequency methodology (sensory/motile carpets) | https://pubmed.ncbi.nlm.nih.gov/9561860/ |
| PMID9646307 | Ciliary beat frequency after sinus surgery | https://pubmed.ncbi.nlm.nih.gov/9646307/ |
| PMID28538134 | **CBD RCT (Dravet)**: convulsive seizures 12.4→5.9/mo vs placebo (NEJM) | https://pubmed.ncbi.nlm.nih.gov/28538134/ |
| PMID29768152 | CBD RCT (Lennox-Gastaut drop seizures, NEJM) | https://pubmed.ncbi.nlm.nih.gov/29768152/ |
| PMID29395273 | CBD RCT (Lennox-Gastaut, Lancet GWPCARE4) | https://pubmed.ncbi.nlm.nih.gov/29395273/ |
| PMID37996536 | Antidepressant/SSRI seizure-risk meta-analysis (SSRI OR 1.48) | https://pubmed.ncbi.nlm.nih.gov/37996536/ |

## 3. EEG databases — metadata / small open files only
| Key | Dataset / terms | URL |
|---|---|---|
| CHBMIT | **CHB-MIT Scalp EEG Database** (PhysioNet). Open Data Commons Attribution License v1.0. 23 cases / 22 pediatric subjects; **198 seizures** (182 in original 23 cases), 256 Hz, 10–20 montage. We parsed all 24 `chbNN-summary.txt` (seizure counts/durations) and read two freely downloadable EDFs (chb01_01 no-seizure, chb01_03 with the annotated 2996–3036 s seizure) to compute Kuramoto R and PLV per state. | https://physionet.org/content/chbmit/1.0.0/ |
| SIENA | **Siena Scalp EEG Database** (PhysioNet). 14 adults, 47 seizures; `subject_info.csv` used (localization T = temporal, lateralization). | https://physionet.org/content/siena-scalp-eeg/1.0.0/ |
| TUH | Temple University Hospital EEG / Seizure Corpus (TUSZ) — summary page only (full corpus is registration-gated, not downloaded). | https://isip.piconepress.com/projects/nedc/html/tuh_eeg/ |
| NEMAR/OPENNEURO | NEMAR / OpenNeuro metadata (910 datasets, 43k participants); epilepsy-iEEG participants.tsv (CC0) carried from the existing epilepsy-sim. | https://nemar.org/ · https://openneuro.org/ |

## 4. MIT OpenCourseWare (CC BY-NC-SA; local PDFs→txt in `sources/ocw/`)
| Key | Material | URL |
|---|---|---|
| OCW_HST151_ANTICONV | HST.151 Principles of Pharmacology — *Neuropharmacology III: Anticonvulsants* (Standaert): seizures = "abnormal synchronous activity"; Na-channel block / GABA enhancement / glutamate antagonism; phenytoin, carbamazepine, barbiturate, valproate, tiagabine, vigabatrin mechanisms. | https://ocw.mit.edu/courses/hst-151-principles-of-pharmacology-spring-2005/ |
| OCW_HST151_ANALG | HST.151 — Analgesics / local anaesthetics lecture (pain pathways). | (same course) |
| OCW_901_DECL | 9.01 Introduction to Neuroscience — *Declarative memory* (familiarity vs recollection; perirhinal; LTP; NMDA/AMPA, Mg²⁺, Ca²⁺). | https://ocw.mit.edu/courses/9-01-introduction-to-neuroscience-fall-2007/ |
| OCW_901_NONDECL | 9.01 — *Non-declarative memory* (Schaffer-collateral LTP). | (same course) |

## 5. Epidemiology (carried from the existing `oroboro-epilepsy-sim/PUBLIC_DATA_INPUTS.md`, same open sources)
GBD 2021 Epilepsy Collaborators (Lancet Public Health 2025); WHO epilepsy fact sheet (7 Feb 2024, "up to 70% seizure-free"); Fiest 2017
(active prevalence 6.38/1000; incidence 61.44/100k py); Chen 2018 (seizure-free 63.7%); Kwan & Brodie 2000; ILAE drug-resistance
definition; trigger surveys (Frucht 2000, Sperling 2008, Nakken 2005, Nanjing 2017, AIIMS 2013); Balabandian 2025 (psilocin
anticonvulsant in mice, 5-HT1A↑/CB1↓). Full table and URLs: `/workspace/oroboro-epilepsy-sim/PUBLIC_DATA_INPUTS.md`.

## 6. Template reused
`/workspace/oroboro-metastasis-ecosystem-bio` — the Metastasis Sim Runner's bio-grounded 3D "fish tank" (3D ellipsoid regions, one-
snapshot simultaneous update, string lock/snap, cilia carpets with sweep/trap, 4-band cell shading + whole=sum-of-parts checks, sponge
+ PIP growth, the `oro` launcher). Design and keys (TEMPLATE_*, CIL_*) are reused here; code is re-implemented for neural dynamics.
