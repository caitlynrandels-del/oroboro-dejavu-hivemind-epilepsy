# Previous launcher (backup / redundancy)

This directory is a frozen snapshot of the launcher tree that was already in this
repository before the 2026-11-28 update. It was not overwritten or deleted.

- **Role:** backup. Use `launcher/oro` (the current launcher) for normal runs.
- **Binary:** `previous/oro` is `oro` 0.1.0, SHA-256
  `c6b41048b37d9eef1d4bf574c7e49ee1a5b53546b52f221d76a3acc6433cc719`
  (byte-identical to the current `launcher/oro`; this snapshot simply preserves
  the thinner tree that was committed first: `oro` + `Makefile` + this short
  README, without `lib/gen_xcode.py` or `PROCESS.md`).
- **File mtimes of this snapshot (America/Denver):** 2026-11-28 13:58:10 MST
  (copied into this repo then).
- **Smoke test:** from the repo root,
  `ORO_STAGES=smoke launcher/previous/oro python launcher/jobs/dejavu`
  The dejavu job stays at `launcher/jobs/dejavu` (not duplicated here) so its
  path to the repo root stays correct.

The original short README from that snapshot follows.

---

# Launcher (same `oro` process as the template)
This reuses the Metastasis Sim Runner's `oro` launcher. The testbed's job lives in `jobs/dejavu/main.py`.

Run the whole pipeline (survey grounding → v1 runs → figures → full sweep):
```
launcher/oro python launcher/jobs/dejavu
```
Select stages: `ORO_STAGES=ground,v1,figures python3 jobs/dejavu/main.py` (or without `oro`, directly).
Speculative testbed only; no clinical claims; no dosing advice.
