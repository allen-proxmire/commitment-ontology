from pathlib import Path
import numpy as np,sys,subprocess

def sample(seed,n,style):
    buf=subprocess.check_output([sys.argv[1]+'/pair',str(seed),str(n),str(style)])
    return np.frombuffer(buf,np.int32).reshape(n,6,16)

def measure(label,rows):
    print(label,len(rows))
    print('arm landed hits same_time open_at_ref observed_at_ref only_ref only_arm still_first first_renewed returned')
    for k in range(6):
        v=rows[:,k,:]
        r=rows[:,0,5]
        print(k,(v[:,5]>=0).sum(),(v[:,5]==1).sum(),v[:,6].sum(),(v[:,7]==1).sum(),(v[:,7]>=0).sum(),
            ((r==1)&(v[:,5]==0)).sum(),((r==0)&(v[:,5]==1)).sum(),
            ((v[:,8]==1)&(v[:,5]>=0)).sum(),v[:,14].sum(),v[:,15].sum())

def reader(train,test):
    for k in range(6):
        a,b=train[:,k],test[:,k]
        a=a[a[:,10]>=0];b=b[b[:,10]>=0]
        y,x=a[:,10],a[:,11];z,w=b[:,10],b[:,11]
        counts=np.bincount(x,minlength=8)
        hits=np.bincount(x,weights=y,minlength=8)
        vote=(.5+.5*np.sign(hits-counts*y.mean()))[w]
        score=(1+vote[z==1].mean()-vote[z==0].mean())/2
        print(k,len(b),'%.6f %.6f %.6f %.6f'%(score,z.mean(),b[:,12].mean(),b[:,13].mean()))

for style in [0,2]:
    train=sample(112410000,24000,style)
    for seed in [97333000,99221000,115820000,117710000]:
        x=sample(seed,15000,style)
        print('layout',style,'seed',seed)
        r=x[:,0]
        late=r[:,1]>=6
        held=late&(r[:,2]==1)
        matched=held&(x[:,:,6].min(axis=1)==1)&(x[:,:,5].min(axis=1)>=0)
        measure('all',x)
        measure('late',x[late])
        measure('other',x[~late])
        measure('held_late',x[held])
        measure('held_matched',x[matched])
        if style==0:
            assert np.all(x[held,0,5]==x[held,3,5])
            assert np.all(x[held,0,6]==x[held,3,6])
        print('ordinary arm N BA vacancy first_held returned')
        reader(train,x)
