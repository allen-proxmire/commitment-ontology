import numpy as np,subprocess,sys
def sample(seed,n,style,policy):
    v=subprocess.check_output([sys.argv[1]+'/interval',str(seed),str(n),str(style),str(policy)])
    return np.frombuffer(v,np.int32).reshape(-1,7)
def data(rows,target):
    x,t,first,now,out,action,distance=rows.T
    y=now if target=='room' else out
    keep=(x>=0)&(y>=0)
    assert t.max()<64 and first.max()<64
    f={'phase':x,'duration':t,'duration_mod':t%8,'refill':first,'refill_to_trigger':t-first,
       'refill_phase':first*8+x,'duration_phase':t*8+x,'two_gaps':(t//2)*32+first//2,
       'known_flight':distance*8+x}
    return {k:v[keep] for k,v in f.items()},y[keep]
print('layout policy seed target feature N bits balanced_accuracy')
for style in [0,2]:
    for policy in [0,255,252]:
        train=sample(56113000,70000,style,policy)
        for seed in [57042000,58802000]:
            test=sample(seed,30000,style,policy)
            for target in ['room','landing']:
                a,y=data(train,target);b,z=data(test,target)
                prior=(y.sum()+.5)/(len(y)+1)
                for k,v in a.items():
                    n=np.bincount(v,minlength=1024)
                    s=np.bincount(v,weights=y,minlength=1024)
                    pred=((s+8*prior)/(n+8))[b[k]]
                    info=np.log2(np.where(z,pred/prior,(1-pred)/(1-prior))).mean()
                    vote=.5+.5*np.sign(pred-prior)
                    ba=(1+vote[z==1].mean()-vote[z==0].mean())/2
                    print(style,policy,seed,target,k,len(z),'%.7f %.6f'%(info,ba))
