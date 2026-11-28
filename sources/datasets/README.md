# Open dataset metadata (not the raw EEG signals)

This folder holds **small, openly licensed metadata and summaries** used to ground the
testbed (seizure annotations, subject tables, page text). It does **not** contain raw
EEG recordings.

**Speculative architecture-testbed modeling only. No clinical claims, no medical or dosing advice.**

## CHB-MIT Scalp EEG Database (PhysioNet)

- **Page:** https://physionet.org/content/chbmit/1.0.0/
- **DOI:** https://doi.org/10.13026/C2K01R
- **License:** [Open Data Commons Attribution License v1.0 (ODC-By 1.0)](https://opendatacommons.org/licenses/by/1-0/)
- **What is in this repo:** `chbNN-summary.txt`, `chbmit_RECORDS.txt`, `chbmit_RECORDS-WITH-SEIZURES.txt`, `chbmit_SUBJECT-INFO.txt`, and a saved copy of the public dataset page. These are small text files.
- **What is not in this repo:** the EDF signal files (each of the two files used for grounding is ~42 MB; the full database is ~42.6 GB). They must be downloaded from PhysioNet if you want to reproduce the Kuramoto R / PLV grounding step (`sim/ground_chbmit.py`).

### Required attribution (ODC-By)

When using this resource, please cite:

1. Guttag, J. (2010). CHB-MIT Scalp EEG Database (version 1.0.0). *PhysioNet*. RRID:SCR_007345. https://doi.org/10.13026/C2K01R
2. The original publication: Ali Shoeb. *Application of Machine Learning to Epileptic Seizure Onset Detection and Treatment.* PhD Thesis, Massachusetts Institute of Technology, September 2009. http://hdl.handle.net/1721.1/54669
3. The standard PhysioNet citation: Pollard, T., Moody, B. E., Lehman, L., Gow, B., Fernandes, C., Xie, C., Johnson, A., Mark, R. G., & Heldt, T. (2026). PhysioNet as a global platform for biomedical research. *Nature Health*. https://doi.org/10.1038/s44360-026-00096-z

Two freely downloadable EDF files were used only for the grounding metrics in
`results/data_grounding/chbmit_grounding.json`:

- `https://physionet.org/files/chbmit/1.0.0/chb01/chb01_01.edf` (no annotated seizure)
- `https://physionet.org/files/chbmit/1.0.0/chb01/chb01_03.edf` (seizure 2996–3036 s)

### Download

From the repository root:

```
bash sources/datasets/download_open_data.sh
```

This fetches metadata (always) and, with `--edf`, the two chb01 EDF files into
`sim/data_cache/` (ignored by git). Files are pulled from the public PhysioNet
open-data bucket (`https://physionet-open.s3.amazonaws.com/`), which does not
require a login.

## Siena Scalp EEG Database (PhysioNet)

- **Page:** https://physionet.org/content/siena-scalp-eeg/1.0.0/
- **DOI:** https://doi.org/10.13026/5d4a-j060
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- **In this repo:** `siena_subject_info.csv`, `siena_RECORDS.txt`, and a saved copy of the public page (metadata only). No EDF/signal files.

Citation: Detti, P. (2020). Siena Scalp EEG Database (version 1.0.0). *PhysioNet*. RRID:SCR_007345. https://doi.org/10.13026/5d4a-j060 — plus the standard PhysioNet citation above.

## Other open metadata

- **NEMAR / OpenNeuro:** public metadata only (CC0 participants tables carried from the earlier epilepsy-sim). https://nemar.org/ · https://openneuro.org/
- **TUH EEG / TUSZ:** the public project page was saved for reference. The full seizure corpus is registration-gated and was **not** downloaded. https://isip.piconepress.com/projects/nedc/html/tuh_eeg/
