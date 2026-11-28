# Launcher (same `oro` process as the template)
This reuses the Metastasis Sim Runner's `oro` launcher. The testbed's job lives in `jobs/dejavu/main.py`.

Run the whole pipeline (survey grounding → v1 runs → figures → full sweep):
```
launcher/oro python launcher/jobs/dejavu
```
Select stages: `ORO_STAGES=ground,v1,figures python3 jobs/dejavu/main.py` (or without `oro`, directly).
Speculative testbed only; no clinical claims; no dosing advice.
