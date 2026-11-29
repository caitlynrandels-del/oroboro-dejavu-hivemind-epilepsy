# Launcher (`oro`) — current vs previous

This repo uses the same `oro` launcher as the Metastasis Sim Runner fish-tank
template. The **dejavu job** lives only at `jobs/dejavu/main.py` (not under
`previous/`).

**Speculative testbed only; no clinical claims; no dosing advice.**

## Which is current, which is the backup

| | Path | Role |
|---|---|---|
| **Current** | `launcher/oro` (this directory) | The latest `oro` 0.1.0 found on the box, plus the complete launcher package (`lib/gen_xcode.py`, `PROCESS.md`, `ORIGINAL_SHA256.txt`, and the generic oro docs in `ORO_README.md`). Use this. |
| **Previous / backup** | `launcher/previous/oro` | Redundant snapshot of the thinner launcher tree that was already in this repo (just `oro`, `Makefile`, and a short README). Kept for redundancy; not overwritten or deleted. |

Both `oro` scripts are **byte-identical** (`oro` 0.1.0, SHA-256
`c6b41048b37d9eef1d4bf574c7e49ee1a5b53546b52f221d76a3acc6433cc719`).
A content `diff` against the Metastasis Sim Runner copy at
`/workspace/oroboro-metastasis-ecosystem-bio/launcher/oro` is empty. The
update in this repo is the **complete package** (the generator and docs that
the first copy did not include). `oro doctor` previously reported
`MISS oro generator — lib/gen_xcode.py is missing next to the oro script`;
the current tree includes that file.

See `VERSIONS.md` for mtimes (America/Denver), comparison notes, and SHA-256.

## Run the dejavu job

From the repository root:

```
# current launcher (preferred)
launcher/oro python launcher/jobs/dejavu

# previous / backup launcher (same job)
launcher/previous/oro python launcher/jobs/dejavu
```

Stages (env `ORO_STAGES`, comma-separated; default `ground,v1,figures,sweep`):

- `smoke` — quick health check: a 1 s baseline tank run and a reconcile check
- `ground` — CHB-MIT grounding
- `v1` — scenarios + substance panel
- `figures` — PNG figures
- `sweep` — full combinatorial sweep

Quick smoke test (does not rerun the long pipeline):

```
ORO_STAGES=smoke launcher/oro python launcher/jobs/dejavu
ORO_STAGES=smoke launcher/previous/oro python launcher/jobs/dejavu
```

You can also call the job without `oro`: `ORO_STAGES=smoke python3 launcher/jobs/dejavu/main.py`.

`oro doctor` checks the toolchain. HTML and Python paths work on Linux; Swift /
visionOS builds need a Mac with Xcode. The generic oro manual is
`ORO_README.md`; the packaging steps `oro` automates are in `PROCESS.md`.
