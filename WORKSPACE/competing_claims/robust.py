"""Common rule for several pulse schedules. No schedule is an input at service."""
from remainder import groups,axis,np,I
from itertools import combinations
from scipy.optimize import linprog

def collect():
    result=[]
    for pair in [(1,4),(2,5),(3,6),(1,5),(2,4),(1,3),(2,6),(20,21)]+list(combinations(range(1,13),2)):
        if any(pair==p for p,w,b in result):
            continue
        rows=groups(pair)
        B=sum(E for h,x,r,E,y in rows if y['bank'] is not None)
        w={}
        for h,x,r,E,y in rows:
            if y['waiting'][0] is not None:
                assert (x,r) not in w
                w[x,r]=E
        result.append((pair,w,B))
    return result

def matrices(data,key):
    keys=sorted({key(x,r) for _,w,B in data for x,r in w})
    out=[]
    for p,w,B in data:
        ops={k:0j*I for k in keys}
        for (x,r),E in w.items():
            ops[key(x,r)]+=E
        out.append((p,list(ops.values()),B))
    return keys,out

def solve(rows,n,constant):
    k=len(rows[0][1])
    def vec(E):
        return axis(E)+([np.trace(E).real/2] if constant else [])
    mat=np.vstack([np.array([vec(E) for E in w]).T for p,w,B in rows[:n]])
    b=-np.hstack([vec(B) for p,w,B in rows[:n]])
    if constant:
        mat=np.c_[mat,np.tile([0.,0.,-1],n)]
    # Minimize largest absolute residual in the independent entries.
    A=np.vstack((mat,-mat))
    lp=linprog(np.r_[np.zeros(mat.shape[1]),1.],A_ub=np.c_[A,-np.ones(len(A))],
               b_ub=np.r_[b,-b],bounds=(0.,1.),method='highs',
               options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert lp.success
    x=lp.x[:k]
    def gap(row):
        _,w,B=row
        E=I-(B+np.einsum('i,ijk->jk',x,w))/2
        return np.ptp(np.linalg.eigvalsh(E))
    return lp.fun,max(map(gap,rows[:n])),max(map(gap,rows[n:]),default=0),x

if __name__=='__main__':
    data=collect()
    print('key type, bins, train size, common mean, residual, training and held-out max spans')
    for name,key in [('tenth',lambda x,r:int(x*10)),('hundredth',lambda x,r:int(x*100)),
                     ('exact',lambda x,r:x),('all',lambda x,r:(x,r))]:
        keys,rows=matrices(data,key)
        for n in (7,8,20,40,len(rows)):
            for common in (False,True):
                a,b,c,x=solve(rows,n,common)
                print(name,len(keys),n,int(common),*[round(z,11) for z in (a,b,c)])
    lows=[]
    highs=[]
    for p,w,B in data:
        A=sum(w.values())
        lows.append(np.linalg.eigvalsh(B)[-1])
        highs.append(np.linalg.eigvalsh(B+A)[0])
    print('common interval if each pulse schedule gets its own coherent effect',
          round(max(lows),10),round(min(highs),10))
    assert max(lows)<.45<min(highs)
    err=0.
    for p,w,B in data:
        A=sum(w.values())
        ev,v=np.linalg.eigh(A)
        assert ev.min()>0
        R=(v*np.sqrt(ev))@v.conj().T
        inv=np.linalg.inv(R)
        E=inv@(.45*I-B)@inv
        assert min(np.linalg.eigvalsh(E))>=0 and max(np.linalg.eigvalsh(E))<=1
        err=max(err,np.linalg.norm(B+R@E@R-.45*I))
    assert err<1e-11
    print('chosen one-winner probability .45, verified schedules',len(data),'error < 1e-11')
