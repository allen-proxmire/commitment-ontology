import subprocess,sys
import numpy as np

def get(seed,n,style):
    buf=subprocess.check_output([sys.argv[1]+'/traffic',str(seed),str(n),str(style)])
    a=np.frombuffer(buf,np.int32).reshape(n,8,12)
    common=(a[:,:,0]>=0).all(axis=1)
    b=a[common]
    same=b[:,1,3]==0
    assert (b[same,1,:]==b[same,2,:]).all()
    return b

def classify(train,test,i):
    y,x=train[:,0],train[:,i]
    z,r=test[:,0],test[:,i]
    hit=np.bincount(x,weights=y,minlength=8)
    tot=np.bincount(x,minlength=8)
    decision=.5+.5*np.sign(hit-y.mean()*tot)
    vote=decision[r]
    return (vote[z==1].mean()+1-vote[z==0].mean())/2

def show(label,a,b):
    print(label,len(b),'%.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f'%(
        b[:,0].mean(),classify(a,b,1),classify(a,b,2),(b[:,3]>0).mean(),
        (b[:,4]>0).mean(),(b[:,5]==0).mean(),(b[:,5]==1).mean(),(b[:,5]==2).mean(),
        b[:,6].mean(),(b[:,8]==1).mean()))

for style in [0,2]:
    train=get(88103000,45000,style)
    for seed in [89820000,91619000]:
        test=get(seed,20000,style)
        print('layout',style,'seed',seed,'train',len(train),'test',len(test))
        print('arm N room actual aligned pass_any inbound_any launched_before C_return other vacant_launch C_refill')
        for k in range(8):
            a,b=train[:,k],test[:,k]
            show(k,a,b)
        for n in [0,1]:
            for k in [0,1,2]:
                a,b=train[:,k],test[:,k]
                show(str(k)+'_pass'+str(n),a[(train[:,1,3]>0)==n],b[(test[:,1,3]>0)==n])
        for k in [0,1,3,4]:
            b=test[:,k]
            print('arm',k,'bin N room prior return other launch_open first_held')
            for x in range(8):
                v=b[b[:,2]==x]
                print(x,len(v),'%.4f %.4f %.4f %.4f %.4f %.4f'%(v[:,0].mean(),(v[:,5]==0).mean(),
                       (v[:,5]==1).mean(),(v[:,5]==2).mean(),v[:,6].mean(),v[:,11].mean()))
            for h in range(3):
                v=b[b[:,5]==h]
                if len(v):print('source',h,len(v),'room %.5f launch %.5f blocked %.5f'%(v[:,0].mean(),v[:,6].mean(),v[:,11].mean()))
