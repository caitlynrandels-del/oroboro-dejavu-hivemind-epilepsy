#!/usr/bin/env python3
"""oro job: Oroboro deja-vu x hive-mind x epilepsy x ENT testbed.
Run with the same launcher process as the template:  launcher/oro python launcher/jobs/dejavu
Stages (ORO_STAGES=comma list; default all): ground, v1, figures, sweep.
Speculative modeling only; no clinical claims; no dosing advice."""
import os, sys, subprocess, time, datetime
JOB=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(JOB,"..","..",".."))
SIM=os.path.join(ROOT,"sim"); LOGS=os.path.join(ROOT,"launcher","logs"); os.makedirs(LOGS,exist_ok=True)
def now(): return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
STAGES={"ground":"ground_chbmit.py","v1":"run_v1.py","figures":"figures.py","sweep":"full_sweep.py"}
def run(stage,script):
    lf=os.path.join(LOGS,f"dejavu_{stage}.log"); print(f"[oro-job dejavu {now()}] stage {stage}: python3 {script}",flush=True)
    with open(lf,"a") as f:
        p=subprocess.Popen(["python3","-u",script],cwd=SIM,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        for line in p.stdout: f.write(line); 
        rc=p.wait()
    if rc!=0: print(f"stage {stage} FAILED rc={rc}; see {lf}"); sys.exit(rc)
    print(f"[oro-job dejavu {now()}] stage {stage} ok",flush=True)
def main():
    want=os.environ.get("ORO_STAGES","ground,v1,figures,sweep").split(",")
    for st in want:
        if st.strip() in STAGES: run(st.strip(),STAGES[st.strip()])
if __name__=="__main__": main()
