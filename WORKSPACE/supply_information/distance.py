import sys,subprocess
import numpy as np
def sample(seed,n,layout):
    buf=subprocess.check_output([sys.argv[1]+'/distance',str(seed),str(n),str(layout)])
    return np.frombuffer(buf,np.int32).reshape(-1,11)
def dataset(rows,window):
    f,x,fine,arrival,current,y,s,phase,b,a,gap=rows.T
    if window!='decision':
        f=s;x=phase;y=b if window=='randomB' else a
    valid=f>=0
    features=dict(none=x*0,stock=f//32,phase=x,joint=f//32*8+x)
    if window=='decision':
        features.update(gap=gap,gap_phase=gap*8+x,fine=fine,fine_joint=f//32*32+fine,current=current,arrival=arrival,
          current_phase=current*8+x,arrival_phase=arrival*8+x,arrival_joint=(arrival*128+f//32)*8+x)
    return {k:v[valid] for k,v in features.items()},y[valid]
print('layout seed moment feature N bits balanced_accuracy')
for layout in range(3):
    tr=sample(41000000,100000,layout)
    for seed in (43000000,45000000):
        te=sample(seed,40000,layout)
        for w in ['decision','randomB','randomA']:
            a,y=dataset(tr,w);b,z=dataset(te,w)
            prior=(y.sum()+.5)/(len(y)+1)
            for k,v in a.items():
                n=np.bincount(v,minlength=4096);s=np.bincount(v,weights=y,minlength=4096)
                pred=((s+8*prior)/(n+8))[b[k]]
                bits=np.log2(np.where(z,pred/prior,(1-pred)/(1-prior))).mean()
                vote=.5+.5*np.sign(pred-prior)
                ba=(1+vote[z==1].mean()-vote[z==0].mean())/2
                print(layout,seed,w,k,len(z),'%.7f %.6f'%(bits,ba))
