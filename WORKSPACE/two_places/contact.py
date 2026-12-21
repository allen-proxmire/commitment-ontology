"""Loss of contact, commitment, and the difference between loss and permanence."""
import numpy as np
from scipy.linalg import expm

def main():
    # State 0: two at A, one at B. State 1: reversed. States 2,3: no live contact.
    # The hidden off states retain the stock split and can re-establish contact.
    # While on, the only stock transfers go 0 <-> 1 and obey P1 exactly.
    for loss,restore in [(.2,.2),(.2,.01),(.2,0.)]:
        a=np.log(2.)
        Q=np.array([[-a-loss,a,loss,0.],[a,-a-loss,0.,loss],
                    [restore,0.,-restore,0.],[0.,restore,0.,-restore]])
        assert np.allclose(Q@np.array([2,1,2,1]),[-a,a,0,0])
        p=np.array([restore,restore,loss,loss])/(2*(loss+restore))
        assert np.allclose(p@Q,0) and np.allclose(p[:,None]*Q,(p[:,None]*Q).T)
        print('loss, restore, live stationary fraction, live probability at t=5,50',
              loss,restore,round(p[:2].sum(),8),
              *[round(expm(t*Q)[0,:2].sum(),8) for t in (5,50)])
        if restore==0: assert p[:2].sum()==0
    # Positive cost by declaration at closure: a different ledger, same local on/off data.
    print('single permanent closure, extra retained amount, remaining P, total')
    for debit in (0.,.01):
        print(debit,3-debit,(3-debit)+debit)
if __name__=='__main__':
    main()
