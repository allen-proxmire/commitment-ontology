"""Read the previous benchmark exactly as committed."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'generated_visits'))
from counts import shares,strings,base
from supply import run,freeze,times,Setup
from fractions import Fraction as Q
from itertools import groupby
from math import ceil,log2,lcm

gain=shares()
def carry(h):
    return sum(f[int(s=='R')] for s,f in zip(h,gain))%1
paths={h:carry(h) for h in strings(6)}
levels=sorted(set(paths.values()))
a,b=gain[6]
assert (a,b)==(Q(3,23),Q(17,37))==gain[7]
def next_time(x,word):
    for i,c in enumerate(word,7):
        x+=a if c=='L' else b
        if x>=1:
            return i
    return None

def changes(h):
    return sum(u!=v for u,v in zip('L'+h,h))
def signature(x,n):
    return tuple(next_time(x,w) for w in strings(n))
def classes(n,points=levels):
    return [list(g) for k,g in groupby(points,key=lambda x:signature(x,n))]
