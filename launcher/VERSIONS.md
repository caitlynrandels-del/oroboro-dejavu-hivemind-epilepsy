# Launcher versions (current vs previous)

Times below are in **America/Denver** (MST, UTC-7). File mtimes on the box
were recorded in UTC and converted.

## Current (`launcher/oro`)

- **Identity:** `oro` 0.1.0 (shell script, 33,111 bytes)
- **SHA-256:** `c6b41048b37d9eef1d4bf574c7e49ee1a5b53546b52f221d76a3acc6433cc719`
- **Package now in this directory:** `oro`, `Makefile`, `lib/gen_xcode.py`,
  `PROCESS.md`, `ORIGINAL_SHA256.txt`, `ORO_README.md` (generic oro docs),
  and this repo's `README.md`.
- **Job (not versioned as a launcher):** `jobs/dejavu/main.py`

### Where this `oro` came from on the box

Every full-size `oro` found on the box has the **same SHA-256**. Only mtimes
differ (copies). There is no newer *content* than this file.

| Location | File mtime (America/Denver) | Notes |
|---|---|---|
| `/workspace/oroboro-launcher/oro` (canonical tree) | 2026-11-27 00:02:56 MST | Original package mtime on the box |
| `/workspace/oroboro-metastasis-ecosystem-bio/launcher/oro` (Metastasis Sim Runner) | 2026-11-28 12:08:50 MST | Same bytes; also has `lib/gen_xcode.py` + `PROCESS.md` |
| `/workspace/oroboro-metastasis-wall/launcher/oro` | 2026-11-28 12:08:50 MST | Same bytes |
| This repo's `launcher/oro` (as first committed) | 2026-11-28 13:58:10 MST | Same bytes; package was missing `lib/` and `PROCESS.md` |
| Latest mtime of the same bytes on the box: `/workspace/gh-push2/eco_new/bio/launcher/oro` | 2026-11-28 17:56:12 MST | Same bytes; a later copy only |

`diff` of this repo's `launcher/oro` vs the Metastasis Sim Runner `oro`:
**identical** (no newer script at the Metastasis path or elsewhere).

A smaller, different script (3,929 bytes, SHA-256
`f7bdc6cfbafd8937f689a848290c086da2d78eae728c24c1fcb1098fe85a5a5a`) exists at
`/workspace/oroboro-method/repos/oroboro-launcher/oro` and
`/workspace/oroboro-prevention-sim/repos/oroboro-launcher/oro`. It is an older
stub, not the current `oro` 0.1.0, and was not used here.

## Previous / backup (`launcher/previous/`)

Frozen snapshot of the thinner launcher tree that was already in this
repository (not overwritten or deleted):

- `previous/oro` — same SHA-256 and version as current
- `previous/Makefile` — identical to current
- `previous/README.md` — this backup note plus the original short README
- File mtimes preserved from the first copy: **2026-11-28 13:58:10 MST**

What was *missing* from that first tree (and is present on current only):
`lib/gen_xcode.py`, `PROCESS.md`, `ORIGINAL_SHA256.txt`, `ORO_README.md`.

## Smoke tests

Both launchers invoke the same job at `launcher/jobs/dejavu` with
`ORO_STAGES=smoke` (a 1 s baseline tank run + reconcile check). Results are
recorded in the repo README and in the GitHub update notes.

## Smoke test results (2026-11-28 19:11 MST, America/Denver)

Command (from the repo root), once with each launcher:

```
ORO_STAGES=smoke launcher/oro python launcher/jobs/dejavu
ORO_STAGES=smoke launcher/previous/oro python launcher/jobs/dejavu
```

| Launcher | `oro -v` | `oro doctor` | dry-run finds job | live `ORO_STAGES=smoke` |
|---|---|---|---|---|
| Current `launcher/oro` | 0.1.0 | python3 OK; **oro generator OK** (`lib/gen_xcode.py` present); Swift/Xcode SKIP (not macOS) | yes, `jobs/dejavu/main.py` | **PASS** — 100 steps, `recon_bad=0` |
| Previous `launcher/previous/oro` | 0.1.0 | python3 OK; **oro generator MISS** (expected: this snapshot has no `lib/`) | yes, same job path | **PASS** — 100 steps, `recon_bad=0` |

