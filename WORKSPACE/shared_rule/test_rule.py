"""Construct each effect once. Freeze it before evaluating new gate strengths."""
from allocation import *

def check(rule,V,B):
    vals=np.linalg.eigvalsh(evaluate(V,B,rule))
    assert vals.min()>-1e-10 and vals.max()<1+1e-10
    return np.ptp(vals,axis=1),vals.mean(axis=1)

def main():
    V,B,rows=cases()
    rules={}
    for a,k,g,expected in [('memory','payments','input',False),('memory','all','input',True),
                   ('memory','all','constant',False),('level','payments','input',False),
                   ('store','payments','input',True),('by_site','dates','input',True),
                   ('joint','all',.45,True)]:
        print(a,k,g,end=' ')
        result=fit(V,B,rows,k,a,g)
        assert bool(result)==expected
        if result:
            rules[a]=result
    for a in ('store','joint'):
        gaps,prob=check(rules[a],V,B)
        print(a,'individual chances range',np.round([1-prob.max()/2,1-prob.min()/2],9).tolist())
        assert max(gaps)<1e-9
        if a=='joint':
            assert max(abs(prob-.45))<1e-9
    for alpha in [0,15,30,45,60,75,89,90]:
        X,Y,_=cases(strength=np.deg2rad(alpha))
        print('degrees',alpha,end=' ')
        for a in ('store','joint'):
            gaps,prob=check(rules[a],X,Y)
            print(a,'max both-paid span, max shift from .45',round(max(gaps),9),
                  round(max(abs(prob-.45)),9),end=' ')
        print()
if __name__=='__main__':
    main()
