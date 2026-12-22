"""Limits on hiding a competition result, under a count-only lottery."""
from claims import effects, np, I, pr, spectrum, norm

def center(E):
    return E-np.trace(E)*I/2

def span(E):
    return float(np.ptp(spectrum(E)))

def main():
    g,events,_=effects()
    A=sum(E for (h,w),E in g.items() if w)
    B=sum(E for (h,w),E in g.items() if len(h)==4)
    a,b=center(A),center(B)
    G=np.array([[np.trace(x@y).real for y in (a,b)] for x in (a,b)])
    assert np.linalg.det(G)>1e-10
    print('Gram determinant',format(np.linalg.det(G),'.12g'))
    t=-G[0,1]/(2*G[0,0])
    assert 0<t<.5
    print('best symmetric probability A wins when waiting',round(2*t,10))
    floor=span(I-B/2-t*A)
    for label,k in [('skip A',0.),('uniform',1/3),('minimax',t),('favor A',.5)]:
        E=I-B/2-k*A
        print(label,'P range, gap, 81 vs 82 gap',
              *[round(x,10) for x in (*spectrum(E),span(E),abs(pr(E,81)-pr(E,82)))])
    # P and D may have different chances. One of them must reveal at
    # least as much as their average. Verify for a grid of feasible policies.
    checked=0
    for i in range(21):
        for j in range(21):
            for k in range(21-j):
                X=I-i/20*B-j/20*A
                Y=I-(1-i/20)*B-k/20*A
                assert max(span(X),span(Y))+1e-12>=floor
                checked+=1
    print('policies checked',checked)
    # Uniform paid count among the newcomers distinguishes B or A success
    # from the two-success branch even if neither looks at identities.
    both=I-B-2*A/3
    print('uniform chance both newcomers paid, range and gap',
          *[round(x,10) for x in (*spectrum(both),span(both))])
    # Waiting allowed even with abundant stock. Promise and fund exactly
    # one newcomer, chosen fairly, and A if pending. Check the participation cost.
    spare=I-A-B
    assert np.min(spectrum(spare))>0
    print('one guaranteed newcomer, chance for each',.5,
          'unused slot probability range',spectrum(spare).round(10).tolist())
    assert norm((B+A+spare)/2-I/2)<1e-12
if __name__=='__main__':
    main()
