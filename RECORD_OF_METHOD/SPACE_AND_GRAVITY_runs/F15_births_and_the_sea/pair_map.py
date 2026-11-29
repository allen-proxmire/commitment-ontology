"""Two joins: how much more (or less) they leave together than apart, by separation d and start offset tau (desk).
C(d, tau) = [E(two joins) - 2 E(one join)] / E(one join); entry B of gradual_birth.py; ring of N places."""
import os, numpy as np, sys, importlib.util
spec=importlib.util.spec_from_file_location("oj",os.path.join(os.path.dirname(os.path.abspath(__file__)),"overlapping_joins.py")); oj=importlib.util.module_from_spec(spec); spec.loader.exec_module(oj)
N=160; T=int(sys.argv[1]); one=oj.run(N,[N//2],[0.0],T)
ds=[1,2,4,8,16,32,64]; taus=[i*T/8 for i in range(0,15)]
print("T = %d; one join alone %.4e; rows d, columns tau/T = %s"%(T," ".join("%.3f"%(t/T) for t in taus) if False else one," ".join("%.2f"%(t/T) for t in taus)),flush=True)
tot=0.0
for d in ds:
    row=[]
    for tau in taus:
        e=oj.run(N,[N//2,N//2+d],[0.0,tau],T)*2; row.append((e-2*one)/one)
    w=np.array(row); integ=(2*np.trapezoid(w,taus))/T          # over tau from -inf to inf, in units of T (C even in tau by the ring's mirror symmetry)
    print("d = %2d: "%d+" ".join("%+.2f"%x for x in row)+"   | sum over tau, /T: %+.3f"%integ,flush=True)
