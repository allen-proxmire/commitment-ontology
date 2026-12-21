"""Static conformal compatibility test in three dimensions, outside sources."""
import numpy as np

I=np.eye(3)
def potential(point,sources):
    v,g,h=0.,np.zeros(3),np.zeros((3,3))
    for mass,x in sources:
        y=point-np.array(x)
        r=np.linalg.norm(y)
        v+=mass/(2*r)
        g-=mass*y/(2*r**3)
        h+=mass*(3*np.outer(y,y)-r*r*I)/(2*r**5)
    return v,g,h

def check(point,sources,rule):
    v,g,h=potential(np.array(point,float),sources)
    if rule=='flat':
        W,N=1.,1-2*v
        f1=f2=n2=0.
        n1=-2.
    elif rule=='shortcut':
        W,N=np.exp(2*v),np.exp(-2*v)
        f1,f2,n1,n2=2.,0.,-2*N,4*N
    else:
        p=1+v
        W,N=p**2,2/p-1
        f1,f2,n1,n2=2/p,-2/p**2,-2/p**2,4/p**3
    df,dn=f1*g,n1*g
    F=f1*h+f2*np.outer(g,g)
    H=n1*h+n2*np.outer(g,g)
    Ric=-F-I*F.trace()+np.outer(df,df)-I*(df@df)
    cov=H-np.outer(df,dn)-np.outer(dn,df)+I*(df@dn)
    # All branches solve the scalar lapse balance div(W grad N)=0.
    assert abs(W*cov.trace())<1e-13
    E=N*Ric-cov
    return W,N,Ric.trace()/W**2,Ric/W**2,E

if __name__=='__main__':
    single=[(.1,(0,0,0))]
    pair=[(.05,(-1,0,0)),(.05,(1,0,0))]
    print('case, W, lapse, spatial scalar, orthonormal Ricci eigenvalues, max |N Ric - Hess N|')
    for rule in ('flat','shortcut','scalar-flat'):
        W,N,R,Ric,E=check((1,0,0),single,rule)
        print(rule,round(W,9),round(N,9),round(R,9),np.round(np.linalg.eigvalsh(Ric),9),f'{abs(E).max():.8g}')
        if rule=='scalar-flat':
            assert abs(E).max()<1e-13 and abs(R)<1e-13 and abs(Ric).max()>.01
    rng=np.random.default_rng(9)
    for x in rng.normal(size=(25,3)):
        assert abs(check(x,single,'scalar-flat')[-1]).max()<1e-12
    W,N,R,Ric,E=check((0,0,0),pair,'scalar-flat')
    print('two-center midpoint',W,round(N,9),R,'residual diagonal',np.round(np.diag(E),9))
    assert abs(R)<1e-13 and np.allclose(E,.05**2* np.diag([4,-2,-2])/1.05**2)
