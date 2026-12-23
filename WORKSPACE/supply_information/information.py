"""Measure predictive information in unseen histories. Only NumPy and Python 3."""
import sys,subprocess
from pathlib import Path
import numpy as np

folder=Path(sys.argv[1])
def sample(seed,n,style,policy,vary):
    buf=subprocess.check_output([str(folder/'sample'),*map(str,(seed,n,style,policy,vary))])
    return np.frombuffer(buf,np.int32).reshape(n,17)

def measurements(a,where,target,swap):
    j=5 if where=='choice' else 0
    f,x=a[:,j],a[:,j+1]
    whole=f//1024
    remainder=(f%1024)//32
    supply=32*whole+remainder
    y={'room':a[:,j+2],'Aroom':a[:,j+3],'phase':a[:,j+4]//2,
       'past':a[:,10],'next':a[:,11],'distance':a[:,12]}[target]
    if swap:y=y[np.arange(len(y))^1]
    active=(f>=0)&(y>=0)
    return dict(none=0*x,wholes=whole,stock=supply,rem=remainder,phase=x,
                coarse=whole*8+x,joint=supply*8+x,clock=a[:,14]),y,active

def analyze(tr,te,where,target,swap,fields,tag):
    k={'phase':4,'distance':3}.get(target,2)
    a,y,m=measurements(tr,where,target,swap)
    b,z,q=measurements(te,where,target,swap)
    prior=(np.bincount(y[m],minlength=k)+.5)/(m.sum()+k*.5)
    h=-np.log2(prior[z[q]]).mean()
    gains={}
    def se(diff):
        # Cluster by shared start and route. Linearize the mean over usable rows.
        block=np.zeros(len(q))
        block[q]=diff-diff.mean()
        block=block.reshape(-1,2).sum(1)
        return block.std(ddof=1)*np.sqrt(len(block))/q.sum()
    for field in fields:
        count=np.bincount(a[field][m]*k+y[m],minlength=1024*k).reshape(-1,k)
        prob=(count+8*prior)/(count.sum(axis=1,keepdims=True)+8)
        pred=prob[b[field][q]]
        improvement=np.log2(pred[np.arange(q.sum()),z[q]]/prior[z[q]])
        gains[field]=improvement
        vote=(pred/prior)
        chosen=vote==vote.max(axis=1,keepdims=True)
        correct=chosen[np.arange(q.sum()),z[q]]/chosen.sum(axis=1)
        ba=np.mean([correct[z[q]==i].mean() for i in range(k)])
        print(*tag,where,target,int(swap),field,int(q.sum()),'%.7f %.7f %.7f %.6f'%(h,improvement.mean(),se(improvement),ba))
    if 'joint' in fields:
        for key in ('stock','phase','coarse'):
            if key in fields:
                delta=gains['joint']-gains[key]
                print(*tag,where,target,int(swap),'extra_vs_'+key,int(q.sum()),'%.7f %.7f %.7f NA'%(h,delta.mean(),se(delta)))
def process(tr,te,tag):
    full=['wholes','rem','stock','phase','coarse','joint','clock']
    for w in ('snapshot','choice'):
        analyze(tr,te,w,'room',False,full,tag)
        analyze(tr,te,w,'room',True,['stock','phase','coarse','joint'],tag)
        if tag[1:3]==(252,0):
            for t in ('phase','Aroom'):
                analyze(tr,te,w,t,False,['stock','phase','joint'],tag)
    if tag[1:3]==(252,0):
        for t in ('past','next')+(('distance',) if tag[0] else ()):
            analyze(tr,te,'choice',t,False,['stock','phase','joint'],tag)
if __name__=='__main__':
    print('layout policy vary test_seed window target swap feature N baseline_bits gain_bits SE balanced_accuracy')
    for style,policy,vary in [(0,252,0),(1,252,0),(2,252,0),(0,252,1),(2,252,1),(0,0,0),(0,255,0)]:
        train=sample(14000000,80000,style,policy,vary)
        for seed in ([18000000,22000000] if not vary and policy==252 else [18000000]):
            test=sample(seed,40000,style,policy,vary)
            process(train,test,(style,policy,vary,seed))
