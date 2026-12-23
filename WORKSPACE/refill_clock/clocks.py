import subprocess,sys
import numpy as np

def sample(seed,n,style):
    data=subprocess.check_output([sys.argv[1]+'/clocks',str(seed),str(n),str(style)])
    return np.frombuffer(data,np.int32).reshape(-1,2,13)

def columns(rows):
    y,early,gap,fill,x,f,ff,fine,reset,draw,zero,start,uniform=rows.T
    assert gap.min()>=0 and gap.max()<64
    return dict(now=y,early=early,gap=gap,fill=fill,x=x,stock=f,local=8*f+x,
                fine=32*f+fine,fill_local=8*ff+fill,remember=8*fill+x,
                counted=8*gap+x,reset=reset,random=draw,zero=zero,
                original=start,uniform=uniform)

def binary(train,test,k,target):
    y,z=train[target],test[target]
    a,b=train[k],test[k]
    p=(y.sum()+.5)/(len(y)+1)
    totals=np.bincount(a,minlength=1024)
    yes=np.bincount(a,weights=y,minlength=1024)
    pred=((yes+8*p)/(totals+8))[b]
    score=.5+.5*np.sign(pred-p)
    pos=z==1
    tpr=score[pos].mean()
    tnr=1-score[~pos].mean()
    ba=(tpr+tnr)/2
    influence=np.where(pos,(score-tpr)/pos.mean(),(1-score-tnr)/(~pos).mean())/2
    info=np.log2(np.where(pos,pred/p,(1-pred)/(1-p))).mean()
    return ba,info,influence

def recover(train,test,k):
    tab=np.bincount(64*train[k]+train['gap'],minlength=64*1024).reshape(-1,64)
    pred=tab.argmax(axis=1)[test[k]]
    pred[tab.sum(axis=1)[test[k]]==0]=tab.sum(axis=0).argmax()
    return (pred==test['gap']).mean()

def shuffled(seed,n,style):
    data=subprocess.check_output([sys.argv[1]+"/shuffle",str(seed),str(n),str(style)])
    y,x,zero=np.frombuffer(data,np.int32).reshape(-1,3).T
    return dict(now=y,x=x,zero=zero)

for style in [0,2]:
    fit=sample(63187000,80000,style)
    for seed in [65314000,67721000]:
        fresh=sample(seed,30000,style)
        print('layout',style,'seed',seed,'paired',len(fit),len(fresh))
        results={}
        for j in [0,1]:
            a,b=[columns(v[:,j]) for v in [fit,fresh]]
            mode=np.bincount(a['gap']).argmax()
            print('wait',j,'room %.5f wrap %.5f modal_hit %.5f'%(
                b['now'].mean(),(b['gap']>=8).mean(),(b['gap']==mode).mean()))
            print('recover',' '.join('%s %.5f'%(k,recover(a,b,k))
                  for k in ['fill','fill_local','x','local','fine']))
            for target,keys in [('early','fill fill_local gap'),
                    ('now','x stock local fine fill remember counted reset random zero original uniform')]:
                for k in keys.split():
                    r=binary(a,b,k,target)
                    print(target,k,'%.6f %.7f'%r[:2])
                    if target=='now':results[j,k]=r
        def contrast(label,weights):
            delta=sum(w*results[k][0] for k,w in weights)
            influence=sum(w*results[k][2] for k,w in weights)
            print(label,'%.6f %.6f'%(delta,influence.std(ddof=1)/len(fresh)**.5))
        for k in ['x','zero','original','uniform']:
            contrast('wait_minus_send_'+k,[((1,k),1),((0,k),-1)])
        for j in [0,1]:
            for k,l in [('zero','original'),('reset','x'),('x','random'),('counted','local')]:
                contrast(str(j)+'_'+k+'_minus_'+l,[((j,k),1),((j,l),-1)])
        contrast('interaction',[((1,'zero'),1),((0,'zero'),-1),
                                ((1,'original'),-1),((0,'original'),1)])
    a=shuffled(63187000,80000,style)
    for seed in [65314000,67721000]:
        b=shuffled(seed,30000,style)
        print('shuffle',style,seed,len(a['now']),len(b['now']),'room %.5f'%b['now'].mean())
        for k in ['x','zero']:
            print('shuffled',k,'%.6f %.7f'%binary(a,b,k,'now')[:2])
