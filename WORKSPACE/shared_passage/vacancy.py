"""What can the far end detect if every traveler is indistinguishable?"""
from itertools import product
import numpy as np

def run(n,bits,through=True):
    # Ports in traversal order around a line, left to right and back.
    j=np.arange(2*n)
    turn=2*n-1-j
    source=np.minimum(j,2*n-j)
    dest=np.minimum(j+1,2*n-1-j)
    indices=[np.where((2*j)%4==t,(j-1)%(2*n),turn) if through else turn for t in range(4)]
    for p in indices:
        assert np.array_equal(dest[p],source)
        assert np.array_equal(np.sort(p),j)
    last=older=np.ones(2*n,int)
    vault=peak=missing=0;least=2
    far=[];echo=[]
    for t in range(4*(n+len(bits))):
        # Each dispatch consumes exactly what landed here one tick ago.
        # One extra tick of hold follows one tick of flight.
        send=older[indices[t%4]]
        if t%4==0:
            echo.append(int(1-send[0]))
            vault+=int(send[0])
            target=1-(bits[t//4] if t//4<len(bits) else 0)
            assert vault>=target
            vault-=target;send[0]=target
        if (t-2*n)%4==0 and t>=2*n:
            far.append(int(1-send[n]))
        assert send.sum()+last.sum()+vault==4*n
        least=min(least,int((send[:n]+send[n:][::-1]).min()))
        peak=max(peak,vault);missing+=2*n-int(send.sum())
        older,last=last,send
    assert least>=1 and vault==0 and min(last)==min(older)==1
    lag=n if through else 1
    assert echo[:lag]==[0]*lag and echo[lag:lag+len(bits)]==list(bits)
    assert missing==2*lag*sum(bits)
    assert far[:len(bits)]==(list(bits) if through or n==1 else [0]*len(bits))
    assert peak==max(sum(bits[max(0,i-lag+1):i+1]) for i in range(len(bits)))
    return peak,missing,least

if __name__=='__main__':
    for n in (1,2,3,4,7):
        for bits in product((0,1),repeat=6):
            for mode in (True,False):run(n,bits,mode)
    print('small line and word controls',5*64*2)
    print('n arrival_tick echo_tick peak_side_stock skipped_crossings min_per_edge_per_tick saved_per_one')
    for n in (1,2,4,8,16,32,64,128,256):
        bits=[1]*n+[0,1,1,0,0,1,0]
        peak,missing,least=run(n,bits)
        run(n,bits,False)
        print(n,2*n-1,4*n-1,peak,missing,least,round(.03*missing/sum(bits),6))
