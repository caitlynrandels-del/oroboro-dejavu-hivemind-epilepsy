#!/usr/bin/env bash
# Download openly licensed PhysioNet metadata (and optionally the two small-ish
# CHB-MIT EDF files used for grounding). No login required.
# Usage:
#   bash sources/datasets/download_open_data.sh          # metadata only
#   bash sources/datasets/download_open_data.sh --edf    # also fetch chb01_01 and chb01_03
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
DEST="$ROOT/sources/datasets"
CACHE="$ROOT/sim/data_cache"
B="https://physionet-open.s3.amazonaws.com"
mkdir -p "$DEST" "$CACHE"

echo "Fetching CHB-MIT metadata (ODC-By 1.0)..."
for f in RECORDS RECORDS-WITH-SEIZURES SUBJECT-INFO; do
  curl -fsSL "$B/chbmit/1.0.0/$f" -o "$DEST/chbmit_$f.txt"
done
for i in $(seq -w 1 24); do
  curl -fsSL "$B/chbmit/1.0.0/chb$i/chb$i-summary.txt" -o "$DEST/chb$i-summary.txt"
done

echo "Fetching Siena metadata (CC BY 4.0)..."
curl -fsSL "$B/siena-scalp-eeg/1.0.0/subject_info.csv" -o "$DEST/siena_subject_info.csv"
curl -fsSL "$B/siena-scalp-eeg/1.0.0/RECORDS" -o "$DEST/siena_RECORDS.txt"

if [[ "${1:-}" == "--edf" ]]; then
  echo "Fetching CHB-MIT chb01_01.edf and chb01_03.edf (~42 MB each) into sim/data_cache/ (gitignored)..."
  curl -fL "$B/chbmit/1.0.0/chb01/chb01_01.edf" -o "$CACHE/chb01_01.edf"
  curl -fL "$B/chbmit/1.0.0/chb01/chb01_03.edf" -o "$CACHE/chb01_03.edf"
  ls -lh "$CACHE"/*.edf
fi
echo "Done. See sources/datasets/README.md for license and required citations."
