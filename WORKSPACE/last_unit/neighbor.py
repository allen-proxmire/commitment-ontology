"""Extra test developed after the original comparison. No new data."""
from math import log
import numpy as np

def main():
    # A--B--C, initially (a,2,1), then (a,1,2). At C=1 the B->C
    # launch rate is positive by P1 and the protected boundary.
    # Unknowns: A->B before, B->A before, A->B after, B->A after.
    constraints=np.array([[1,-1,0,0],[0,0,1,-1],[0,0,0,1],[1,0,-1,0]],float)
    assert np.linalg.matrix_rank(constraints)==4
    assert np.linalg.matrix_rank(constraints[:3])==3
    print('a, before A to B, before B to A, after A to B, B to C trigger rate, AB direction share')
    for a in range(1,9):
        rhs=np.array([log(a/2),log(a),0.,0.])
        u=np.linalg.solve(constraints,rhs)
        assert np.allclose(u,[log(a),log(2),log(a),0.])
        print(a,*np.round([*u[:3],log(2),u[0]/(u[0]+u[1])],9))
        if a==4:
            altr=np.array([log(4)+log(2),2*log(2),log(4),0.])
            print('remembered-total alternative following an immediate update, residuals',
                  np.round(constraints@altr-rhs,9))
            assert np.allclose((constraints@altr-rhs)[:3],0)
            # A does not learn. Extra prior traffic cannot continue at the boundary.
            stale=altr.copy(); stale[2]=stale[0]
            print('alternative if A cannot update, residuals',np.round(constraints@stale-rhs,9))
            assert np.isclose((constraints@stale-rhs)[1],log(2))
            print('next event probabilities, AB, BA, BC, CB',np.round([.5,.25,.25,0.],9))
            rates=np.array([u[0],u[1],log(2),0.])
            assert np.allclose(rates/rates.sum(),[.5,.25,.25,0])
    # A positive B->C rate at b>2 only forces one drop in this example.
    # At b=3, a=4, an extra ln(2) on AB can persist at b=2 if
    # no further drop to one is available before information reaches A.
    for b in (3,2):
        ab=log(4)+log(2); ba=log(b)+log(2)
        assert np.isclose(ab-ba,log(4/b))
        print('without reaching floor, b, possible rates',b,round(ab,9),round(ba,9))
if __name__=='__main__': main()
