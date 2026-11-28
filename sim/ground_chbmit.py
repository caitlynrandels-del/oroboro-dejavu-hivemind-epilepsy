#!/usr/bin/env python3
"""Ground hive-synchrony targets in the open CHB-MIT Scalp EEG Database (PhysioNet, ODC-By 1.0).
(1) parse all chbNN-summary.txt -> seizure count & duration distribution (DIRECT INPUT / DERIVED)
(2) read two small open EDF files of case chb01 (chb01_01: no seizure; chb01_03: seizure 2996-3036 s per summary)
    -> Kuramoto order parameter R and mean pairwise PLV across 18 bipolar channels in theta (4-8 Hz) and beta (13-30 Hz),
    for interictal (chb01_01), pre-ictal (chb01_03 2700-2990 s) and ictal (2996-3036 s) windows (DERIVED).
Speculative architecture testbed; no clinical claims."""
import os, re, glob, json, numpy as np
from scipy.signal import butter, sosfiltfilt, hilbert
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "sources", "datasets"); OUT = os.path.join(ROOT, "results", "data_grounding"); os.makedirs(OUT, exist_ok=True)
def parse_summaries():
    rows = []
    for f in sorted(glob.glob(os.path.join(SRC, "chb[0-9][0-9]-summary.txt"))):
        case = os.path.basename(f)[:5]; t = open(f).read()
        for blk in re.split(r"File Name:\s*", t)[1:]:
            name = blk.split()[0]
            st = re.findall(r"Seizure\s*\d*\s*Start Time:\s*(\d+)", blk); en = re.findall(r"Seizure\s*\d*\s*End Time:\s*(\d+)", blk)
            for a, b in zip(st, en): rows.append(dict(case=case, file=name, start_s=int(a), end_s=int(b), dur_s=int(b) - int(a)))
    return rows
def read_edf(path):
    with open(path, "rb") as f:
        h = f.read(256); ns = int(h[252:256]); nrec = int(h[236:244]); drec = float(h[244:252])
        hh = f.read(256 * ns); g = lambda o, w: [hh[o + i * w:o + (i + 1) * w].decode().strip() for i in range(ns)]
        labels = g(0, 16); o = 16 * ns + 80 * ns + 8 * ns
        pmin = np.array(g(o, 8), float); pmax = np.array(g(o + 8 * ns, 8), float); dmin = np.array(g(o + 16 * ns, 8), float); dmax = np.array(g(o + 24 * ns, 8), float)
        nsamp = np.array(g(o + 32 * ns + 80 * ns, 8), int)
        raw = np.frombuffer(f.read(), dtype="<i2")
    spr = nsamp.sum(); raw = raw[: nrec * spr].reshape(nrec, spr); fs = nsamp[0] / drec
    sig = np.stack([raw[:, i * nsamp[0]:(i + 1) * nsamp[0]].reshape(-1) for i in range(ns)]).astype(float)
    gain = (pmax - pmin) / (dmax - dmin); sig = (sig - dmin[:, None]) * gain[:, None] + pmin[:, None]
    return labels, fs, sig
def sync_metrics(x, fs, band):
    sos = butter(4, band, btype="band", fs=fs, output="sos"); ph = np.angle(hilbert(sosfiltfilt(sos, x, axis=1), axis=1))
    R = np.abs(np.exp(1j * ph).mean(0)).mean()
    n = ph.shape[0]; z = np.exp(1j * ph); P = np.abs(z @ z.conj().T) / ph.shape[1]; iu = np.triu_indices(n, 1)
    return float(R), float(P[iu].mean())
def main():
    rows = parse_summaries(); d = np.array([r["dur_s"] for r in rows])
    json.dump(rows, open(os.path.join(OUT, "chbmit_seizures_parsed.json"), "w"), indent=0)
    summ = dict(n_seizures_parsed=len(rows), n_cases=len({r["case"] for r in rows}), n_files_with_seizure=len({r["file"] for r in rows}),
                dur_median_s=float(np.median(d)), dur_mean_s=float(d.mean()), dur_p10_s=float(np.percentile(d, 10)), dur_p90_s=float(np.percentile(d, 90)),
                dur_min_s=int(d.min()), dur_max_s=int(d.max()))
    cache = os.path.join(HERE, "data_cache"); res = {}
    if os.path.exists(os.path.join(cache, "chb01_03.edf")):
        lab, fs, s1 = read_edf(os.path.join(cache, "chb01_01.edf")); lab3, fs3, s3 = read_edf(os.path.join(cache, "chb01_03.edf"))
        keep = [i for i, l in enumerate(lab) if l and l != "-" and i < 18]          # 18 distinct bipolar channels
        sz = [r for r in rows if r["file"] == "chb01_03.edf"][0]; a, b = sz["start_s"], sz["end_s"]
        W = {"interictal_chb01_01_600-900s": s1[keep, int(600 * fs):int(900 * fs)], "preictal_chb01_03_2700-2990s": s3[keep, int(2700 * fs):int(2990 * fs)],
             "ictal_chb01_03_%d-%ds" % (a, b): s3[keep, int(a * fs):int(b * fs)], "postictal_chb01_03_%d-%ds" % (b + 10, b + 300): s3[keep, int((b + 10) * fs):int((b + 300) * fs)]}
        for wn, x in W.items():
            # 10-s sub-windows, averaged (so windows of different length are comparable)
            out = {}
            for bn, band in {"theta_4_8": (4, 8), "beta_13_30": (13, 30), "gamma_30_45": (30, 45)}.items():
                seg = int(10 * fs); vals = [sync_metrics(x[:, k:k + seg], fs, band) for k in range(0, x.shape[1] - seg + 1, seg)]
                out[bn] = dict(R=float(np.mean([v[0] for v in vals])), PLV=float(np.mean([v[1] for v in vals])), n_windows=len(vals))
            res[wn] = out
        res["channels"] = [lab[i] for i in keep]; res["fs_hz"] = fs
    json.dump(dict(summary=summ, chb01_sync=res), open(os.path.join(OUT, "chbmit_grounding.json"), "w"), indent=1)
    print(json.dumps(dict(summary=summ, chb01_sync=res), indent=1))
if __name__ == "__main__": main()
