"""Optimistic additional local draw to hide a count in endpoint stocks."""

def minimum(K,counts,allow_hops):
    # All amounts are in units of the deposit. One hop transports K.
    # Exact interval condition for the same final L deficit c in units
    # of one deposit, additionally spending e deposits in total.
    for e in range(K+1):
        for c in range(0,K+e+1):
            witness=[]
            for k in counts:
                for j in (range(-2,3) if allow_hops else (0,)):
                    left=c-k+K*j
                    if 0<=left<=e:
                        assert k+left-K*j==c and K-k+(e-left)+K*j==K+e-c
                        witness.append((k,j,left,e-left))
                        break
                else:
                    break
            if len(witness)==len(counts):
                return e,c,witness

if __name__=='__main__':
    print('K | add over all counts with transfers, w/o transfers, conditional L with transfers')
    for K in (2,3,4,8,16,32,64):
        allk=list(range(K+1))
        e,c,w=minimum(K,allk,True)
        d=minimum(K,allk,False)[0]
        given=minimum(K,allk[1:],True)[0]
        assert (e,d,given)==(K-1,K,K-1)
        print(K,e,d,given)
        if K==4:
            print('example L,R final deficits',c,K+e-c)
            print('k, R to L packets, extra on L, extra on R')
            for row in w:
                print(*row)
    # For the simple no-transfer, post-selected scheme, k=1..K
    # after selecting one of the K draws as the L outcome.
    for K in (2,4,64):
        for k in range(1,K+1):
            Lextra,Rextra=K-k,k-1
            assert Lextra+Rextra==K-1 and k+Lextra==K and K-k+Rextra==K-1
