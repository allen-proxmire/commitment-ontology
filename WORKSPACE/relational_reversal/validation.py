"""Check terminal recursion independently by sampling ordered histories."""
import numpy as np
from fork import make,base,contrast
from echo import overlap

def trials(k,d,n,rng):
    first,left,right=make(k)
    def gain(energy):
        s=overlap(energy,d)
        return (base['eta']+(1-base['eta'])*s)*np.exp(-.5*(base['recoil']*energy)**2)
    g=np.full(n,gain(np.array([first]))[0])
    photons=np.ones(n,dtype=int)
    for lines in (left,right):
        ordinary=gain(lines)
        merged=gain(lines[1:]+lines[:-1])
        prev=np.zeros(n,dtype=bool)
        for j in range(len(lines)):
            x=rng.random(n)
            dark=(~prev)&(j>0)&(x<base['dark'])
            skip=(~prev)&(j>0)&(j<len(lines)-1)&(x>=base['dark'])&(x<base['dark']+base['skip'])
            simple=~(prev|dark|skip)
            photons+=simple|skip
            g[dark]*=base['dark_overlap']
            g[simple]*=ordinary[j]
            if j<len(lines)-1:
                g[skip]*=merged[j]
            prev=skip
    return np.array([photons>=50,g,g*(photons<50)])

if __name__=='__main__':
    rng=np.random.default_rng(3109)
    for k in (49,50,51,54,60):
        x=trials(k,6,120000,rng)
        err=abs(x.mean(axis=1)-contrast(k)[:3])
        se=x.std(axis=1)/np.sqrt(x.shape[1])
        print(k,'absolute deviations',err,'standard errors',se)
        assert np.all(err<6*se+1.e-4)
