"""Scattered joins with their start times spread over a short or a long window (desk). Ring 160, 80 joins on random links, T = 16."""
import os, numpy as np, importlib.util, sys
spec=importlib.util.spec_from_file_location("oj",os.path.join(os.path.dirname(os.path.abspath(__file__)),"overlapping_joins.py")); oj=importlib.util.module_from_spec(spec); spec.loader.exec_module(oj)
N=160; T=16; M=80; one=oj.run(N,[N//2],[0.0],T)
print("T = %d, %d joins on a ring of %d; one alone %.4e"%(T,M,N,one),flush=True)
for W in (0,2,4,8):
    out=[]
    for seed in (1,2,3):
        rng=np.random.default_rng(seed); sp=sorted(rng.choice(N,M,replace=False).tolist()); st=(rng.random(M)*W*T).tolist() if W else [0.0]*M
        out.append(oj.run(N,sp,st,T)/one)
    print("  starts spread over %d T: per born place, of one alone: %s  (mean %.2f)"%(W," ".join("%.2f"%x for x in out),np.mean(out)),flush=True)
