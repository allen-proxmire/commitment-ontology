"""Event supply controls. Transfer at one pair, input from a separate neutral loop."""
import numpy as np
from cadence import S,law

def main():
    # Ring of 4, exactly one occupied lane per link. No irreversible draw
    # for a neutral passage. Check two periods including direction.
    plus={0,2}; minus={1,3}; crossings=[]
    for t in range(8):
        assert not plus&minus and plus|minus==set(range(4))
        crossings.append(int(0 in plus)-int(0 in minus))
        plus={(x+1)%4 for x in plus};minus={(x-1)%4 for x in minus}
    print('local ring crossing signs',crossings)
    assert sum(crossings)==0 and sum(map(abs,crossings))==8
    # Time reweighting if a passage's duration changes with local supply.
    for tag,tau in [('constant',lambda a,b:1.),('scaled by total',lambda a,b:(a+b)/3),
                    ('slower when concentrated',lambda a,b:1+((a-b)/(a+b))**2)]:
        out=[]
        for M in (4,6):
            k,p,Q=law(M,'sender')
            w=p*tau(k,M-k)
            out.append(w[M//2-1]/w.sum())
        print(tag,'flow ratio in duration units and time balance at 4 and 6',
              *np.round([tau(2,1)/tau(4,2),*out],9))
    # If accepted moves alone trigger subsequent input, the stream has at
    # most one successor per pulse. Start from one neutral input.
    for a,b in [(1,1),(2,1),(2,2),(4,2)]:
        prompt=sum(1/(j+1) for n in (a,b) for j in range(1,n))/(2*S)
        print('sole trigger',a,b,'chance of an immediate successor',round(prompt,9))
        assert prompt<.16
    # Even granting any rank, acceptance needs a stop (p=1/2). At most one
    # output. Surviving m generations has probability <= 2**(-m).
    print('upper bound after 20 single-trigger generations',2**-20)
    # A separate restrictive accounting: every neutral event is charged.
    for M in (2,3,4,6):
        print('M, ceiling on paid passages before touching protected reserves, delta=.01',M,100*(M-2))

if __name__=='__main__': main()
